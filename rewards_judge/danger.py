"""Danger score of a resting order: cancel while chance of a fill x expected loss after it is larger than the reward at stake. Recordings only: no orders, no keys.
Rules fixed before the first full run:
  learn   17-23 December: chance of a fill in the 10 s after the 300 ms delay (logistic), loss 30 minutes after a fill (linear), from states of the plain quoter
  choose  24-25 December, 300 ms: the limit k (cancel when danger > k x reward at stake, back when under k/2 and 2 s later)
  score   26 December 00:00 to 29 December 10:59, once, everything frozen; delays 50, 100, 300 and 1,000 ms
Markets: pools of $100 a day or more without live-data and GPU markets, up to 400 shares minimum size, no cash limit, every hour starts flat. The bot sees each event only after it happened.
gain = reward (middle estimate) minus loss 30 minutes after every fill, against no extra cancel. PASS = gain above zero, above the placebo (same pauses, 20 minutes later in the hour), 95% range over blocks of 6 hours above zero, at 300 ms.
Extra: the $500 account paper_mc_nogpu_500 with its cash limit, with and without the danger score, from its state of 25 December, counted from 26 December.
danger.py fetch | hours learn|choose|score | fit | pick | account base|danger | report"""
import json, math, os, random, shutil, subprocess, sys, tarfile, time
from collections import defaultdict, deque
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import rn1bot.mmsim as mm
from rn1bot.mmsim import MakerEngine, Params

WIN, DELAY, LEADS, HOUR = 10_000, 300, (50, 100, 300, 1000, 5000), 3_600_000
NAMES = ["queue ahead", "size at best", "size against", "imbalance", "ticks behind best", "spread", "queue change 5 s", "queue change 60 s", "trades against 5 s", "trades against 60 s", "trades with 60 s", "mid move against 5 s", "mid move against 60 s", "events 10 s", "p(1-p)", "hours to end", "pairs off", "adds"]


class Track:
    """running averages of one market; every average holds only what happened before the present event"""
    __slots__ = ("t", "q", "e5", "e60", "tr", "mid", "m5", "m60", "n", "seen", "pay", "hold", "since", "ring", "nxt", "grid")
    def __init__(self):
        self.t = 0; self.q = {}; self.e5 = {}; self.e60 = {}; self.tr = [0.] * 4; self.mid = self.m5 = self.m60 = None; self.n = 0.; self.seen = 0; self.pay = 0.; self.hold = {"bid": 0, "ask": 0}; self.since = {"bid": 0, "ask": 0}; self.ring = {"bid": deque(), "ask": deque()}; self.nxt = {"bid": 0, "ask": 0}; self.grid = -1


class Score:
    def __init__(self, m): self.a, self.b, self.c, self.d = m["a"], m["b"], m["c"], m["d"]
    def danger(self, x, size, t):
        """expected loss in $ over the next 10 s"""
        z, v = self.a, self.c
        for i, j, y in zip(self.b, self.d, x): z += i * y; v += j * y
        return size * v / 100 / (1 + math.exp(-max(-30., min(30., z))))


class Engine(MakerEngine):
    """the unchanged quoter plus: collect (states for learning) | score (cancel by danger) | windows (given pauses)"""
    def __init__(self, *a, collect=0, score=None, k=1.0, windows=None, seed=0, **kw):
        self.tk = defaultdict(Track); self.collect, self.score, self.k, self.win = collect, score, k, windows; self.windows, self.placed, self.rows, self.pre, self.mids = [], [], [], [], []; self.rng = random.Random(seed); super().__init__(*a, **kw)
    def set_side(self, s, side, t, new, tid=""):
        if new is not None:
            if self.tk[tid].hold[side]: new = None
            else: self.placed.append((t, side))
        super().set_side(s, side, t, new, tid)
    def pause(self, s, tid, side, t, on):
        w = self.tk[tid]
        if on: w.hold[side] = 1; w.since[side] = t; self.set_side(s, side, t, None, tid); self.cash_free is None or self._reserve(tid, s)
        else: w.hold[side] = 0; self.windows.append((tid, side, w.since[side], t))
    def on_event(self, tid, t, k, side_v, px, sz, rtv):
        s = self.st.get(tid)
        if s is None: return
        w = self.tk[tid]; px, sz = float(px), float(sz)  # plain floats: faster than numpy scalars
        if self.win is not None:
            for side in ("bid", "ask"):
                on = any(a <= t < b for a, b in self.win.get((tid, side), ()))
                if on != bool(w.hold[side]): self.pause(s, tid, side, t, on)
        rw, m0, nf = s.rw, s.minutes, len(self.fills_log); super().on_event(tid, t, k, side_v, px, sz, rtv)
        if s.minutes > m0 and s.rw > rw: w.pay = (s.rw - rw) / (s.minutes - m0)
        if not (self.collect or self.score): return
        for f in self.fills_log[nf:] if self.collect else ():
            r = w.ring["bid" if f[2] == "yes" else "ask"]
            for L in LEADS:
                x = next((x for u, x in reversed(r) if u <= t - L), None)
                if x is not None: self.pre.append((tid, t, f[2], f[3], f[4], L, w.pay, self.size_of[tid], *x))
        self.look(s, w, tid, t, k, px, sz)
    def look(self, s, w, tid, t, k, px, sz):
        tk, size = self.tick_of[tid], self.size_of[tid]
        if k == 1 or not s.bids or not s.asks: return                          # inside a snapshot the book is not whole
        bb, ba = max(s.bids), min(s.asks)
        if bb >= ba or (k == 0 and t - w.seen < 1000 and (px < bb - 5.5 * tk or px > ba + 5.5 * tk)): return
        w.seen = t; mid = (bb + ba) / 2; dt = max(t - w.t, 0) if w.t else 0; d5, d10, d60 = math.exp(-dt / 5e3), math.exp(-dt / 1e4), math.exp(-dt / 6e4); w.t = t; old = w.mid if w.mid is not None else mid
        w.m5 = old + ((w.m5 if w.m5 is not None else mid) - old) * d5; w.m60 = old + ((w.m60 if w.m60 is not None else mid) - old) * d60; w.mid = mid; w.n = w.n * d10 + 1; tr = w.tr; tr[0] *= d5; tr[1] *= d60; tr[2] *= d5; tr[3] *= d60
        if k == 2: j = 0 if px < old else 2 if px > old else None; tr[j or 0] += 0 if j is None else sz; tr[(j or 0) + 1] += 0 if j is None else sz
        if self.collect and t // 10_000 != w.grid: w.grid = t // 10_000; self.mids.append((tid, t, mid))
        nb = sum(s.bids.get(round(bb - i * tk, 4), 0.) for i in range(4)); na = sum(s.asks.get(round(ba + i * tk, 4), 0.) for i in range(4)); net = s.yes - s.no; left = math.log(max(self.end_of[tid] - t / 1000, 60.) / 3600) if self.end_of[tid] < 1e12 else 9.; back = self.prm.ticks_back * tk
        for side, lv, op, best, ob, sg, near, far, x5, x60, y60, held in (("bid", s.bids, s.asks, bb, ba, 1, nb, na, tr[0], tr[1], tr[3], net), ("ask", s.asks, s.bids, ba, bb, -1, na, nb, tr[2], tr[3], tr[1], -net)):
            o = getattr(s, side); live = o is not None and o.ahead == o.ahead and o.left > 0 and not o.dead_at; p = o.price if live else round(best - sg * back, 4); q = o.ahead if live else lv.get(p, 0.); off = max(int(round((best - p) * sg / tk)), 0)
            for i in range(min(off, 12)): q += lv.get(round(best - sg * i * tk, 4), 0.)
            pq = w.q.get(side, q); e5 = w.e5[side] = pq + (w.e5.get(side, q) - pq) * d5; e60 = w.e60[side] = pq + (w.e60.get(side, q) - pq) * d60; w.q[side] = q; L = math.log1p
            x = (L(q / size), L(lv[best] / size), L(op[ob] / size), (near - far) / (near + far) if near + far else 0., min(off, 5), min((ba - bb) / tk, 10.), math.log((q + size) / (e5 + size)), math.log((q + size) / (e60 + size)), L(x5 / size), L(x60 / size), L(y60 / size), max(-5., min(5., (w.m5 - mid) * sg * 100)), max(-5., min(5., (w.m60 - mid) * sg * 100)), L(w.n), mid * (1 - mid), left, float(held <= -1), float(held >= 1))
            if self.collect:
                if live:
                    r = w.ring[side]; r.append((t, x))
                    while len(r) > 1 and r[1][0] <= t - LEADS[-1]: r.popleft()
                    if t >= w.nxt[side] or self.rng.random() < .01:
                        if w.nxt[side]: self.rows.append((tid, t, side, w.pay, size, *x))
                        w.nxt[side] = t + int(self.rng.expovariate(1 / 20_000))
                continue
            stake = self.k * w.pay * (2 / 3 if .1 <= mid <= .9 else 1.) * WIN / 60_000
            if not w.pay: continue
            d = self.score.danger(x, size, t)
            if w.hold[side]:
                if d < stake / 2 and t >= w.since[side] + 2000: self.pause(s, tid, side, t, False)
            elif live and d > stake: self.pause(s, tid, side, t, True)
    def close(self, t):
        for tid, w in self.tk.items():
            for side in ("bid", "ask"):
                if w.hold[side]: self.windows.append((tid, side, w.since[side], t)); w.hold[side] = 0


def shifted(windows, h0, by=1_200_000):
    out = defaultdict(list)
    for tid, side, a, b in windows: u = h0 + (a - h0 + by) % HOUR; e = u + b - a; out[tid, side] += [(u, e)] if e <= h0 + HOUR else [(u, h0 + HOUR), (h0, e - HOUR)]
    return dict(out)


def losses(f, m, sec):
    """cents a share lost sec seconds after each fill (+ = we lose), at the last mid known by then; unknown when no mid came after the fill"""
    if not len(f): return np.zeros(0)
    a = pd.DataFrame({"i": range(len(f)), "token": f.token.to_numpy(), "t0": f.t.to_numpy("int64"), "t": f.t.to_numpy("int64") + sec * 1000}).sort_values("t"); b = m[["token", "t", "mid"]].assign(t=m.t.astype("int64"), u=m.t.astype("int64")).sort_values("t"); j = pd.merge_asof(a, b, on="t", by="token").sort_values("i"); v = np.where(j.u > j.t0, j.mid, np.nan)
    return (f.cost.to_numpy() - np.where(f.side.to_numpy() == "yes", v, 1 - v)) * 100


def logistic(X, y, w, ridge=1.0, steps=60):
    """chance of y, Newton steps; a step that makes the fit worse is halved"""
    Z = np.c_[np.ones(len(X)), X]; b = np.zeros(Z.shape[1]); p0 = np.average(y, weights=w); b[0] = math.log(p0 / (1 - p0)); R = np.diag([0.] + [ridge] * X.shape[1]); cost = lambda b, e: float((w * (np.logaddexp(0, e) - y * e)).sum() + b @ R @ b / 2); e = Z @ b; now = cost(b, e)
    for _ in range(steps):
        p = 1 / (1 + np.exp(-np.clip(e, -30, 30))); d = np.linalg.solve((Z * (w * p * (1 - p))[:, None]).T @ Z + R + 1e-9 * np.eye(len(b)), Z.T @ (w * (y - p)) - R @ b); s = 1.
        while s > 1e-6 and (new := cost(b + s * d, Z @ (b + s * d))) > now: s /= 2
        if s <= 1e-6: break
        b = b + s * d; e = Z @ b; done = now - new < 1e-7 * abs(now); now = new
        if done: break
    return b


def marks(gain, placebo):
    r = np.random.default_rng(1); g, p = np.asarray(gain, float), np.asarray(placebo, float); lo, hi = np.quantile(g[r.integers(0, len(g), (10_000, len(g)))].sum(1), [.025, .975])
    return {"gain": g.sum(), "placebo": p.sum(), "lo": lo, "hi": hi, "PASS": bool(g.sum() > 0 and g.sum() > p.sum() and lo > 0)}


H = Path(os.getenv("JUDGE_HOME", ".")); PRM = Params("danger", size=100, ticks_back=1, jump_c=2.0, pull_ms=60_000, rewards=True, rebate_bps=0, inv_cap=300, exit_ticks=1)


def simulate(rec, toks, prm, **kw):
    """one hour of one version: (engine, result per market, fills)"""
    box, old = [], mm.MakerEngine
    def make(*a, **k): box.append(Engine(*a, **k, **kw)); return box[0]
    mm.MakerEngine = make
    try: res, fl = mm.simulate(rec, prm, tokens=toks)
    finally: mm.MakerEngine = old
    box[0].close(int(rec["book"].ts_ms.max())); return box[0], res, fl


def hour(root, key):
    """markets and book of one recorded hour"""
    from rn1bot.bookfills import load, load_meta
    from rn1bot.paper_rewards import LIVE_DATA
    comp, meta = load_meta(root, only=key); toks = set()
    for m in meta.values():
        s = f"{m.get('question') or ''} {m.get('event_slug') or ''}"
        if float(m.get("rate_per_day") or 0) >= 100 and float(m.get("rewards_min_size") or 0) <= 400 and not LIVE_DATA.search(s) and "ornn" not in s.lower(): toks.add(m["tokens"][0])
    return load(root, only=key, keep_tokens=toks | {comp[t] for t in toks}, extras=False, markets=(comp, meta)), toks


X = [f"x{i}" for i in range(len(NAMES))]; KS = (.5, 1., 2., 4.); LAT = (50, 100, 300, 1000)
VERSIONS = {"learn": ["base_300"], "choose": ["base_300", "big_300"] + [f"danger{k:g}_300" for k in KS], "score": ["base_300", "big_300"] + [f"{v}_{l}" for l in LAT for v in (("danger", "placebo") if l == 300 else ("base", "danger", "placebo"))]}


def label(rows, fills):
    """was the order of this state filled between the delay and 10 s later?"""
    y = np.zeros(len(rows)); g = {k: np.sort(v.t.to_numpy()) for k, v in fills.groupby(["token", fills.side.map({"yes": "bid", "no": "ask"})])}
    for k, i in rows.groupby(["token", "side"]).indices.items():
        if k in g: t = rows.t.to_numpy()[i] + DELAY; y[i] = np.searchsorted(g[k], t + WIN, "right") > np.searchsorted(g[k], t, "right")
    return y


def work(a):
    """all versions of one recorded hour, one file each for states, fills, mids and sums"""
    per, tag, model = a; import dataclasses; t0 = time.time(); run, key = tag.split(":"); out = H / "out" / per; name = run + "_" + key.replace("/", "_"); rec, toks = hour(H / "rec" / run / "recorder", key)
    if not toks or not len(rec["book"]): return f"{tag} empty"
    h0 = int(pd.Timestamp(f"{key[:4]}-{key[4:6]}-{key[6:8]} {key[9:11]}:00", tz="UTC").timestamp() * 1000); F, S, win = [], [], {}
    for v in VERSIONS[per]:
        n, l = v.split("_"); prm = dataclasses.replace(PRM, latency_ms=int(l), big_usd=5000. if n == "big" else 0.); kw = {}
        if n.startswith("danger"): kw = {"score": Score(model), "k": float(n[6:] or model["k"])}
        if n == "placebo": kw = {"windows": shifted(win[l], h0)}
        if v == "base_300": kw = {"collect": 1}
        e, res, fl = simulate(rec, toks, prm, **kw)
        if n == "danger": win[l] = e.windows
        if v == "base_300":
            pd.DataFrame(e.mids, columns=["token", "t", "mid"]).to_parquet(out / f"mids_{name}.parquet"); pd.DataFrame(e.pre, columns=["token", "t", "side", "cost", "size", "lead", "pay", "order", *X]).to_parquet(out / f"pre_{name}.parquet"); R = pd.DataFrame(e.rows, columns=["token", "t", "side", "pay", "order", *X]); R["y"] = label(R, fl if len(fl) else pd.DataFrame({"token": [], "t": [], "side": []})); R.astype({x: "float32" for x in X}).to_parquet(out / f"rows_{name}.parquet")
        if len(fl): F.append(fl[["token", "t", "side", "cost", "size"]].assign(version=v))
        if len(res): S.append({"version": v, "tag": tag, "hour": key, "markets": len(res), "minutes": int(res.minutes.sum()), "reward": res.reward.sum(), "pes": res.reward_pes.sum(), "sold": (res.cash + res.liq_value).sum(), "pauses": len(e.windows), "paused_h": sum(b - a for *_, a, b in e.windows) / HOUR})
    (pd.concat(F) if F else pd.DataFrame({"token": [], "t": [], "side": [], "cost": [], "size": [], "version": []})).to_parquet(out / f"fills_{name}.parquet"); pd.DataFrame(S).to_parquet(out / f"sums_{name}.parquet"); return f"{tag} markets {len(toks)} events {len(rec['book'])} {time.time() - t0:.0f} s"


def hours(per):
    from rn1bot.paper_rewards import _hours
    a, b = os.environ["DANGER_FROM"], os.environ["DANGER_TO"]; T = [f"{r.parent.name}:{k}" for _, r, k in _hours(H / "rec") if a <= k.replace("/", "_") <= b]; model = None if per == "learn" else json.loads((H / "model/model.json").read_text()); (H / "out" / per).mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(4) as p:
        for m in p.map(work, [(per, t, model) for t in T]): print(m, flush=True)


def read(per, kind):
    """all hours of one kind; hours without rows are left out, because an empty table turns the columns into another type and the fit stops"""
    A = [pd.read_parquet(f) for f in sorted((H / "out" / per).glob(f"{kind}_*.parquet"))]; return pd.concat([a for a in A if len(a)] or A[:1], ignore_index=True)


def fit_model(R, P):
    """R: states with y (filled) | P: states 300 ms before each fill with loss (cents a share)"""
    x = R[X].to_numpy(float); mu, sd = x.mean(0), x.std(0) + 1e-9; b = logistic((x - mu) / sd, R.y.to_numpy(float), np.ones(len(R)), 10.); P = P[P.loss.notna()]; z = np.c_[np.ones(len(P)), (P[X].to_numpy(float) - mu) / sd]; w = P["size"].to_numpy(float); w = w / w.mean(); c = np.linalg.solve((z * w[:, None]).T @ z + np.diag([0.] + [100.] * len(X)), z.T @ (w * P.loss.clip(-20, 20).to_numpy()))
    return {"a": b[0] - float((b[1:] / sd) @ mu), "b": (b[1:] / sd).tolist(), "c": c[0] - float((c[1:] / sd) @ mu), "d": (c[1:] / sd).tolist(), "per_sd": {n: [round(float(u), 3), round(float(v), 3)] for n, u, v in zip(NAMES, b[1:], c[1:])}}


def auc(y, s):
    r = pd.Series(s).rank().to_numpy(); n = y.sum(); return float((r[y > 0].sum() - n * (n + 1) / 2) / (n * (len(y) - n)))


def parts(m, D_): x = D_[X].to_numpy(float); return 1 / (1 + np.exp(-np.clip(m["a"] + x @ np.array(m["b"]), -30, 30))), m["c"] + x @ np.array(m["d"])


def quality(m, per, k):
    """does the score know anything on hours it never saw, and how early?"""
    R, P = read(per, "rows"), read(per, "pre"); P["loss"] = losses(P, read(per, "mids"), 1800); p, v = parts(m, R); stake = lambda d: k * d.pay * (2 / 3) * WIN / 60_000; flag = (p * v * R.order / 100 > stake(R)) & (R.pay > 0); Q = P[(P.lead == DELAY) & P.loss.notna()]; _, qv = parts(m, Q)
    T = [f"states {len(R)}, filled {R.y.mean():.4%} | fill chance, 0.5 = no knowledge: {auc(R.y.to_numpy(), p):.3f} | loss after a fill, correlation {np.corrcoef(qv, Q.loss)[0, 1]:+.3f}, mean loss {np.average(Q.loss, weights=Q['size']):+.2f} c, {len(Q)} fills | orders under alarm at a random moment {flag.mean():.2%}"]
    for L in LEADS:
        q = P[(P.lead == L) & P.loss.notna()]; a, b = parts(m, q); f = (a * b * q.order / 100 > stake(q)) & (q.pay > 0); bad = q.loss > 0; T.append(f"  {L:5d} ms before the fill: alarm in {f[bad].mean():.1%} of {bad.sum()} losing fills and {f[~bad].mean():.1%} of {(~bad).sum()} other fills; loss with alarm {q.loss[f].mean():+.2f} c, without {q.loss[~f].mean():+.2f} c")
    return T


def table(per):
    """one row per version and block of 6 hours: reward, loss after fills, net; and the totals as text"""
    F, S, M = read(per, "fills"), read(per, "sums"), read(per, "mids"); blk = lambda t: pd.to_datetime(t, unit="ms").dt.floor("6h")
    for h in (60, 1800, 7200): F[f"l{h}"] = -losses(F, M, h) * F["size"] / 100
    F["unknown"] = F.l1800.isna(); F["b"] = blk(F.t); S["b"] = pd.to_datetime(S.hour, format="%Y%m%d/%H").dt.floor("6h"); g = S.groupby(["version", "b"])[["reward", "pes", "sold", "pauses", "paused_h", "minutes"]].sum(); f = F.groupby(["version", "b"])[["l60", "l1800", "l7200", "size", "unknown"]].sum(); f["fills"] = F.groupby(["version", "b"]).size(); T = g.join(f).fillna(0.); T["net"] = T.reward + T.l1800; T["net_pes"] = T.pes + T.l1800; T["net_60s"] = T.reward + T.l60; T["net_2h"] = T.reward + T.l7200; T["net_sold"] = T.reward + T.sold; return T


def lines(T):
    A = T.groupby("version").sum(); return [f"{'version':14s} {'reward':>9s} {'fills':>6s} {'fill result 30 min':>18s} {'c a share':>9s} {'net':>9s} {'pessimistic':>11s} {'net 60 s':>9s} {'net 2 h':>9s} {'net sold':>9s} {'pauses':>7s} {'hours':>7s}"] + [f"{v:14s} {r.reward:9.2f} {r.fills:6.0f} {r.l1800:18.2f} {100 * r.l1800 / max(r['size'], 1):9.2f} {r.net:9.2f} {r.net_pes:11.2f} {r.net_60s:9.2f} {r.net_2h:9.2f} {r.net_sold:9.2f} {r.pauses:7.0f} {r.paused_h:7.1f}" for v, r in A.iterrows()]


def pick():
    m = json.loads((H / "model/model.json").read_text()); T = table("choose"); G = {k: float(T.loc[f"danger{k:g}_300"].net.sum() - T.loc["base_300"].net.sum()) for k in KS}; m["k"] = max(G, key=G.get); m["choose_gain"] = {str(k): round(v, 2) for k, v in G.items()}; (H / "model/model.json").write_text(json.dumps(m, indent=1)); save("choose.txt", ["CHOOSING, 24-25 December", *lines(T), f"gain by limit k: {m['choose_gain']} -> k = {m['k']:g}", *quality(m, "choose", m["k"])]); T.to_csv(res_dir() / "choose.csv")


def res_dir(): d = Path(os.environ["RESULTS_DIR"]) / "danger"; d.mkdir(parents=True, exist_ok=True); return d


def save(n, L): (res_dir() / n).write_text("\n".join(L) + "\n", encoding="utf8"); print("\n".join(L), flush=True)


def fit():
    R, P = read("learn", "rows"), read("learn", "pre"); P["loss"] = losses(P, read("learn", "mids"), 1800); m = fit_model(R, P[P.lead == DELAY]); (H / "model").mkdir(exist_ok=True); (H / "model/model.json").write_text(json.dumps(m, indent=1)); save("fit.txt", ["LEARNING, 17-23 December (same hours, so too good)", *quality(m, "learn", 1.), "effect of one standard deviation: log odds of a fill, loss after it in cents", *(f"  {n:24s} {a:+.3f} {b:+.3f}" for n, (a, b) in m["per_sd"].items())])


def report():
    m = json.loads((H / "model/model.json").read_text()); T = table("score"); L = ["SCORE, 26-29 December, limit k = %g" % m["k"], *lines(T), ""]; idx = T.loc["base_300"].index; d = lambda a, b, c="net": (T.loc[a][c].reindex(idx).fillna(0) - T.loc[b][c].reindex(idx).fillna(0)).to_numpy()
    for l in (300, 50, 100, 1000):
        for c in ("net", "net_pes", "net_2h", "net_sold"): x = marks(d(f"danger_{l}", f"base_{l}", c), d(f"placebo_{l}", f"base_{l}", c)); L.append(f"danger, {l} ms, {c:8s}: gain {x['gain']:+8.2f} (95% {x['lo']:+.2f} to {x['hi']:+.2f}), placebo {x['placebo']:+8.2f} -> {'PASS' if x['PASS'] else 'FAIL'}{'   <- the verdict' if (l, c) == (300, 'net') else ''}")
    x = marks(d("big_300", "base_300"), np.zeros(len(idx))); L += [f"big-trade pull, 300 ms, net: gain {x['gain']:+.2f} (95% {x['lo']:+.2f} to {x['hi']:+.2f})", "", *quality(m, "score", m["k"])]; T.to_csv(res_dir() / "score.csv"); A = {}
    for v in ("base", "danger"):
        f = H / "account" / f"{v}.csv"
        if f.exists(): q = pd.read_csv(f, dtype={"hour": str}); gap = q.inventory_liq - q.inventory_usd; q["sold"] = q.reward + q.fill_pnl + gap.diff().fillna(0); A[v] = q[q.hour >= "20261226/00"]
    if len(A) == 2:
        L += ["", "Account paper_mc_nogpu_500, $500 with cash limit, from 26 December"] + [f"  {v:7s} hours {len(q)} reward {q.reward.sum():.2f} fills {q.fills.sum():.0f} fill result {q.fill_pnl.sum():.2f} net if sold {q.sold.sum():.2f}" for v, q in A.items()]; b = lambda q: q.groupby(pd.to_datetime(q.hour, format="%Y%m%d/%H").dt.floor("6h")).sold.sum(); g = (b(A["danger"]) - b(A["base"])).fillna(0).to_numpy(); x = marks(g, np.zeros(len(g))); L.append(f"  gain {x['gain']:+.2f} (95% {x['lo']:+.2f} to {x['hi']:+.2f})")
    save("RESULT.txt", L)


def account(v):
    """the $500 account with its own rules, cash limit and official state; only the engine changes"""
    import judge; a = "paper_mc_nogpu_500"; e = judge.settings(a); start = e.pop("PAPER_START_AFTER", None); e.pop("PAPER_RANK_FROM", None); out = H / "acc" / v / a; shutil.rmtree(out, ignore_errors=True); shutil.copytree(H / "start" / a, out); os.environ.update(e, PAPER_CASH_LIMIT="1", PAPER_DIR=str(out), PAPER_REC_DIR=str(H / "rec"), PAPER_RANK_FROM=str(H / "main/paper"))
    import rn1bot.paper_rewards as pr
    if v == "danger": m = json.loads((H / "model/model.json").read_text()); mm.MakerEngine = lambda *b, **k: Engine(*b, **k, score=Score(m), k=m["k"])
    pr.run(do_fetch=False, start_after=start); (H / "account").mkdir(exist_ok=True); shutil.copy(next(out.glob("bankroll_*")) / "ledger.csv", H / "account" / f"{v}.csv")


def fetch():
    """replay code of one fixed commit, account states and recordings, all checksums tested"""
    import setup; from concurrent.futures import ThreadPoolExecutor
    A = setup.releases("rwd"); (H / "rec").mkdir(parents=True, exist_ok=True); names = {}
    with ThreadPoolExecutor(8) as e: F = list(e.map(lambda a: setup.grab(a, H / "rec"), A))
    for f in F:
        run = H / "rec" / f.stem.split("_")[-1]
        with tarfile.open(f) as t: t.extractall(run, filter="data")
        for q in run.glob("**/assets*.jsonl"): names.setdefault(q, {}).update(dict.fromkeys(q.read_text().splitlines()))
        f.unlink()
    for q, L in names.items(): q.write_text("\n".join(L) + "\n")
    print("recordings", len(F), "bytes", sum(a["size"] for a in A), flush=True)


if __name__ == "__main__": globals()[sys.argv[1]](*sys.argv[2:])
