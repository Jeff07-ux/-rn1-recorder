"""Idea 2: pull our orders when a related market jumps. No orders, no keys.
related = same subject (cluster_key), or the questions share a rare name (a capitalised word found in 2 to 60 of the hour's markets).
wide(X, H): a related market's mid moves X cents or more within 60 s (spread 5 c or less): both sides only pair off for H minutes, from 0.5 s after the move.
fam(H): the bot's own unused switch family_pull_ms (jump or adding fill in a quoted market of the same subject).
placebo: the same windows of the same hour, moved by 20 minutes inside the hour.
Fixed before the first run: the version is CHOSEN on 20-25 December (best gain over base, mean of middle and pessimistic net if sold, in % of the bankroll, both accounts added) and SCORED on 25-29 December.
PASS = gain with the cautious reward above zero in both accounts, above its placebo in both, and the 95% range of the summed gain (blocks of 6 hours) above zero.
related.py replay <period> <account> <version> | related.py all <period> <parallel>"""
import os, re, shutil, subprocess, sys, time
from collections import Counter, defaultdict, deque
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(os.environ["JUDGE_HOME"]); ACC = ("paper_mc_nogpu_500", "paper_r100_j5_5k")
V = {"base": {}, "fam10": {"fam": 10}, "fam60": {"fam": 60}, "wide2c10": {"x": 2, "h": 10}, "wide3c30": {"x": 3, "h": 30}, "wide5c60": {"x": 5, "h": 60}, "wide2c10_placebo": {"x": 2, "h": 10, "p": 1}, "wide3c30_placebo": {"x": 3, "h": 30, "p": 1}, "wide5c60_placebo": {"x": 5, "h": 60, "p": 1}}
STOP = set("Will What Which When Does The This That There Before After Between January February March April June July August September October November December Democratic Republican President United States Party First Yes Over Under More Less Than".split())
def groups(meta, cluster_key):
    first = {m["tokens"][0]: m for m in meta.values() if m.get("tokens")}; W = {t: {w for w in re.findall(r"\b[A-ZÀ-Þ][\w'’-]{3,}", str(m.get("question") or "")) if w not in STOP} for t, m in first.items()}; n = Counter(w for s in W.values() for w in s); by = defaultdict(set)
    for t, m in first.items():
        by["c:" + cluster_key(m.get("event_slug") or t)].add(t)
        for w in W[t]:
            if 2 <= n[w] <= 60: by[w].add(t)
    rel = defaultdict(set)
    for s in by.values():
        for t in s: rel[t] |= s
    return {t: s - {t} for t, s in rel.items()}
def jumps(ev, x):
    """times (ms) at which the mid stands x cents or more away from any mid of the last 60 s; at most one a minute"""
    bids, asks, out, q, snap, last = {}, {}, [], deque(), None, -10**15
    for t, k, side, p, z, rt in ev:
        if k == 1:
            if snap != (t, rt): bids.clear(); asks.clear(); snap = (t, rt)
        else: snap = None
        d = asks if side else bids
        if z > 0: d[p] = z
        else: d.pop(p, None)
        if k == 1 or not bids or not asks: continue
        b, a = max(bids), min(asks)
        if a <= b or a - b > .0501: continue
        m = (a + b) / 2
        while q and q[0][0] < t - 60000: q.popleft()
        if t - last >= 60000 and q and max(abs(m - v) for _, v in q) * 100 >= x - 1e-6: out.append(t); last = t
        if not q or q[-1][1] != m: q.append((t, m))
    return out
def replay(per, a, v):
    import judge, pandas as pd, numpy as np
    s = V[v]; e = judge.settings(a); start = e.pop("PAPER_START_AFTER", None); e.pop("PAPER_RANK_FROM", None); out = H / "out" / f"{per}_{v}" / a; shutil.rmtree(out, ignore_errors=True)
    if per == "score": shutil.copytree(H / "start" / a, out)
    else: out.mkdir(parents=True); start = "2026122014"
    if "fam" in s: e["PAPER_SET"] = ";".join(x for x in (e.get("PAPER_SET"), f"family_pull_ms={s['fam'] * 60000}") if x)
    os.environ.update(e, PAPER_CASH_LIMIT="1", PAPER_DIR=str(out), PAPER_REC_DIR=str(H / "rec"), PAPER_RANK_FROM=str(H / "main/paper"), RN1_ROOT=str(H / "main")); sys.path.insert(0, str(H / "main")); os.chdir(H / "main")
    import judge_hook, rn1bot.mmsim as mm, rn1bot.paper_rewards as pr
    if "x" in s:
        load = pr.load; stat = Counter()
        def wide(root, only=None, keep_tokens=None, extras=True, markets=None):
            comp, meta = markets; G = groups(meta, mm.cluster_key); ours = {t for t in keep_tokens if t in G}; lead = set().union(*(G[t] for t in ours)) if ours else set()
            rec = load(root, only=only, keep_tokens=set(keep_tokens) | lead, extras=extras, markets=markets); b = rec["book"]; d = b[b.token_id.isin(lead | ours) & (b.kind != 2)].sort_values(["ts_ms", "kind"], kind="stable"); J = {}
            for t, g in d.groupby("token_id", sort=False): J[t] = jumps(zip(g.ts_ms.astype("int64").tolist(), g.kind.tolist(), g.side.tolist(), np.round(g.price.astype(float), 4).tolist(), g["size"].astype(float).tolist(), g.rt.tolist()), s["x"])
            h0 = pr._hour_ts(only) * 1000
            for t in ours:
                w = sorted({j for r in G[t] for j in J.get(r, ())}); w = [h0 + (j - h0 + 1_200_000) % 3_600_000 for j in w] if s.get("p") else w
                if w:
                    n = [[j + 500, j + s["h"] * 60000] for j in w]; stat["markets"] += 1; stat["pulls"] += len(n)
                    for P in (mm.PULL_BID, mm.PULL_ASK): P[t] = pr._merged([[int(u), int(z)] for u, z in zip(*P.get(t, ((), ())))] + n)
            stat["hours"] += 1; rec["book"] = b[b.token_id.isin(set(keep_tokens))].reset_index(drop=True); return rec
        pr.load = wide
    judge_hook.go(start)
    if "x" in s: (out / "stat.txt").write_text(str(dict(stat)))
def everything(per, n):
    def one(j):
        t = time.time(); r = subprocess.run([sys.executable, "-W", "ignore", __file__, "replay", per, *j], capture_output=True, text=True, cwd=Path(__file__).parent); print(per, *j, f"{time.time() - t:.0f} s", "" if not r.returncode else "FAILED " + r.stderr[-2500:], flush=True); return r.returncode
    with ThreadPoolExecutor(n) as p: bad = sum(map(bool, p.map(one, [(a, v) for v in V for a in ACC])))
    import pandas as pd; R = []
    for v in V:
        for a in ACC:
            out = H / "out" / f"{per}_{v}" / a; f = next(out.glob("bankroll_*"), None)
            if f is None or not (f / "ledger.csv").exists(): continue
            L = pd.read_csv(f / "ledger.csv", dtype={"hour": str, "run": str}); d = pd.concat(pd.read_parquet(q) for q in (out / "published").glob("*.parquet")); d = d[d.account == "bank"]; T0 = "20261225/17" if per == "score" else "20261220/15"; old = L[L.hour < T0]; g0 = float((old.inventory_liq - old.inventory_usd).iloc[-1]) if len(old) else 0.; L = L[L.hour >= T0].reset_index(drop=True); s = d.groupby(["run", "hour"])[["mid", "pes", "strict", "cautious"]].sum()
            L = L.drop(columns=[c for c in ("mid", "pes") if c in L]).merge(s.reset_index(), on=["run", "hour"], how="left").fillna({"mid": 0, "pes": 0, "strict": 0, "cautious": 0}); gap = L.inventory_liq - L.inventory_usd; L["pnl"] = L.fill_pnl + gap.diff().fillna(gap - g0); L["version"], L["account"], L["period"] = v, a, per; L["stat"] = (out / "stat.txt").read_text() if (out / "stat.txt").exists() else ""; R.append(L[["period", "account", "version", "run", "hour", "hours_covered", "fills", "notional", "mid", "pes", "strict", "cautious", "fill_pnl", "pnl", "stat"]])
    o = Path(os.environ["RESULTS_DIR"]) / "related"; o.mkdir(exist_ok=True); pd.concat(R).round(5).to_csv(o / f"{per}.csv", index=False); return bad
if __name__ == "__main__":
    if sys.argv[1] == "replay": replay(*sys.argv[2:5])
    else: sys.exit(bool(everything(sys.argv[2], int(sys.argv[3]))))
