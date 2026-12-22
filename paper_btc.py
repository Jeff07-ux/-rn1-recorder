"""Paper account that posts orders around a free fair price in the Bitcoin price markets (2026-12-22). No real orders, no secrets.

Fair price: Binance only. Up / Down markets settle on 60-second averages (Chainlink TWAP; Binance averages gave the settled winner in 98.2% of
1,630 markets), "above K" markets on a Binance close. Volatility: 10-second returns, x0.85, fitted on those 1,630 markets (data/state/wallet_32ed).
Quotes: a buy order for each outcome at `edge` below its fair price, 20 shares, at most 60 unpaired shares a market, prices 5c to 95c, never crossing
the book; re-checked every 0.5 s. Up + Down pairs are merged at $1. Every order and every cancel takes `delay` seconds to arrive.
Fills: only from recorded taker trades. An order joins the back of the displayed queue; it fills after the shares ahead of it traded, or at once when a
trade goes through its price. Cancels of others count only when the level gets smaller than our place in it. Our orders do not change the market.
Accounts ($500 each, own cash): MAIN is the declared test; the others only show how the result depends on distance and delay.
Usage: python paper_btc.py [--local RECORDER_DIR] [--out DIR] [--start YYYYMMDDHH] [--max N]"""
import argparse, csv, gzip, json, math, multiprocessing, os, re, shutil, tarfile, time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import requests

from rn1bot.bookfills import REPO
from rn1bot.http import GAMMA_API, Http

ROOT = Path(__file__).resolve().parent
BANK, SIZE, MAX_NET, STEP, FINE, LO, HI = 500.0, 20.0, 60.0, 0.5, 0.1, 0.05, 0.95
FAST, SLOW = ("5m", "15m"), ("1h", "4h", "day_updown", "above_1h", "above_day")
MAIN = "main_2c_500ms"
VARIANTS = {MAIN: dict(edge=.02, delay=.5), "edge_1c": dict(edge=.01, delay=.5), "edge_3c": dict(edge=.03, delay=.5),
            "edge_5c": dict(edge=.05, delay=.5), "delay_200ms": dict(edge=.02, delay=.2), "delay_1s": dict(edge=.02, delay=1.0),
            "delay_2s": dict(edge=.02, delay=2.0), "only_5m_15m": dict(edge=.02, delay=.5, kinds=FAST),
            "only_1h_to_day": dict(edge=.02, delay=.5, kinds=SLOW),
            # Quant ideas (2026-12-22), one at a time against MAIN, then together. Values were set before any result.
            "q1_time_distance": dict(edge=.01, delay=.5, move=1.0),              # 1c + the fair price's typical move during our delay
            "q2_pull": dict(edge=.02, delay=.5, pull=.01),                       # no order for 2 s on the side the fair price moved against by 1c in 1 s
            "q3_predict": dict(edge=.02, delay=.5, pred=True),                   # fair price of the Bitcoin price expected in 1 s (other feeds, sizes)
            "q4_inventory": dict(edge=.02, delay=.5, skew=.01),                  # Avellaneda-Stoikov: 1c wider / tighter per 20 unpaired shares
            "q5_blend": dict(edge=.02, delay=.5, blend=.5),                      # half our fair price, half the market's mid price
            "q6_small": dict(edge=.02, delay=.5, size=10.0, max_net=20.0),       # Kelly-sized limits
            "q7_all": dict(edge=.01, delay=.5, move=1.0, pull=.01, pred=True, skew=.01, size=10.0, max_net=20.0),
            "q8_all_fast": dict(edge=.01, delay=.2, move=1.0, pull=.01, pred=True, skew=.01, size=10.0, max_net=20.0, step=.1)}
VOL, NOISE = 0.85, 0.6e-4
FEEDS = ("binance_fut", "coinbase", "okx_swap", "bybit_perp")
STOP = {"5m": 5, "15m": 5, "1h": 10, "4h": 10}          # seconds before the end at which quoting stops
LEN = {"5m": 300, "15m": 900, "1h": 3600, "4h": 14400, "day_updown": 86400}


def cdf(x):
    x = np.clip(np.asarray(x, float), -8, 8)
    t = 1 / (1 + .2316419 * np.abs(x))
    y = np.exp(-x * x / 2) / math.sqrt(2 * math.pi) * t * (.31938153 + t * (-.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429))))
    return np.where(x > 0, 1 - y, y)


def klines(interval: str, a: int, b: int) -> tuple[np.ndarray, np.ndarray]:
    """Binance closes for every step from a to b (unix seconds), gaps filled forward."""
    st = {"1s": 1, "1m": 60}[interval]
    a, b = a // st * st, b // st * st

    def g(s):
        for i in range(4):
            try:
                r = requests.get("https://data-api.binance.vision/api/v3/klines", timeout=40,
                                 params={"symbol": "BTCUSDT", "interval": interval, "startTime": s * 1000, "limit": 1000})
                r.raise_for_status()
                return [(z[0] // 1000, float(z[4])) for z in r.json()]
            except requests.RequestException:
                if i == 3:
                    raise
                time.sleep(2)
    with ThreadPoolExecutor(6) as ex:
        d = dict(z for o in ex.map(g, range(a, b, 1000 * st)) for z in o)
    s = pd.Series(d).sort_index().reindex(range(a, b, st)).ffill().bfill()
    return s.index.to_numpy(), s.to_numpy(float)


class Prices:
    """Binance history (1 s, 1 min) and the live best bid / ask stream of the recorded hour."""

    def __init__(self, a: int, b: int, spot: pd.DataFrame):
        self.t1, self.p1 = klines("1s", a - 4000 - 14400, b + 1)
        self.tm, self.pm = klines("1m", a - 3 * 86400, b)
        self.c1 = np.concatenate([[0], np.cumsum(self.p1)])
        l, m = np.log(self.p1), np.log(self.pm)
        r = np.zeros(len(l)); r[10:] = (l[10:] - l[:-10]) ** 2 / 10
        self.v1 = np.concatenate([[0], np.cumsum(r)])
        q = np.zeros(len(m)); q[1:] = np.diff(m) ** 2 / 60
        self.vm = np.concatenate([[0], np.cumsum(q)])
        self.rt, self.mid = spot.rt.to_numpy(float), ((spot.b + spot.a) / 2).to_numpy(float)

    def avg(self, a, b):                                  # mean of the seconds a .. b-1
        i, j = np.clip(np.asarray(a) - self.t1[0], 0, len(self.p1) - 1).astype(int), np.clip(np.asarray(b) - self.t1[0], 1, len(self.p1)).astype(int)
        return (self.c1[j] - self.c1[i]) / np.maximum(j - i, 1)

    def live(self, t):                                    # last mid received by time t, nan when the stream is silent for 15 s
        i = np.searchsorted(self.rt, t, side="right") - 1
        ok = (i >= 0) & (t - self.rt[np.maximum(i, 0)] < 15)
        return np.where(ok, self.mid[np.maximum(i, 0)], np.nan)

    def var(self, t, left):                               # variance per second, from finished seconds only
        j = np.clip(np.floor(t).astype(int) - self.t1[0], 3700, len(self.p1))
        fast = .5 * (self.v1[j] - self.v1[j - 600]) / 600 + .5 * (self.v1[j] - self.v1[j - 3600]) / 3600
        k = np.clip((np.floor(t).astype(int) // 60 * 60 - self.tm[0]) // 60, 1441, len(self.pm))
        slow = (self.vm[k] - self.vm[k - 1440]) / 1440
        w = np.clip((left - 900) / (6 * 3600), 0, .7)     # the longer to go, the more the last 24 hours count
        return (VOL + (1 - VOL) * w / .7) ** 2 * ((1 - w) * fast + w * slow)      # x0.85 was fitted on 5/15 minutes only


def fair(P: Prices, m: dict, t: np.ndarray, full: bool = False):
    """Probability of the first outcome (Up / Yes) at times t; nan when it must not be quoted.
    full: also its change per unit of log price (delta) and its typical move in one second."""
    end, kind = m["end_ts"], m["kind"]
    left, S = end - t, P.live(t)
    if kind.startswith("above"):
        ref = m["K"]
    elif m["twap"]:
        s = int(end - LEN[kind])
        ref = P.avg(s - 60, s)
    else:
        i = np.searchsorted(P.tm, end - LEN[kind] - 60)
        ref = P.pm[min(i, len(P.pm) - 1)]
    mean, h = S.copy(), left.copy()
    if m["twap"]:                                         # the end price is an average of the last 60 seconds
        h = left - 40
        z = left < 60
        if z.any():
            e = np.floor(t[z]).astype(int)
            n = np.maximum(e - (end - 60), 0)
            mean[z] = (P.avg(np.minimum(end - 60, e - 1), e) * n + S[z] * (60 - n)) / 60
            h[z] = np.maximum(left[z], 0) ** 3 / (3 * 3600)
    v = P.var(t, left)
    sd = np.sqrt(v * np.maximum(h, .05) + NOISE ** 2)
    z = np.log(mean / ref) / sd
    f = cdf(z)
    start = end - LEN[kind] if kind in LEN else -1e18
    f = np.where((t >= start + 1) & (left > STOP.get(kind, 30)), f, np.nan)
    if not full:
        return f
    delta = np.exp(-z * z / 2) / math.sqrt(2 * math.pi) / sd * (np.clip(left, 0, 60) / 60 if m["twap"] else 1.0)
    return f, delta, delta * np.sqrt(v)


# ------------------------------------------------------------------ expected Bitcoin move in the next second
def features(spot: pd.DataFrame, feeds: pd.DataFrame, t: np.ndarray) -> np.ndarray:
    """Known at time t: spot's own last moves and size imbalance; for each other feed its gap to spot against the last 30 s and its last moves."""
    def at(d, c, tt):
        return d[c].to_numpy(float)[np.maximum(np.searchsorted(d.rt.to_numpy(), tt, side="right") - 1, 0)]

    def imb(d):
        x, y = at(d, "bq", t), at(d, "aq", t)
        return (x - y) / np.maximum(x + y, 1e-9)
    lm = lambda d, tt: np.log((at(d, "a", tt) + at(d, "b", tt)) / 2)
    sp = lm(spot, t)
    X = [np.ones(len(t)), (sp - lm(spot, t - .2)) * 1e4, (sp - lm(spot, t - 1)) * 1e4, imb(spot)]
    for k in FEEDS:
        d = feeds[feeds.s == k] if len(feeds) else feeds
        if len(d) < 100:
            X += [np.zeros(len(t))] * 4                   # feed blocked or missing: no information
            continue
        x = lm(d, t)
        gap = pd.Series((x - sp) * 1e4)
        fresh = t - d.rt.to_numpy()[np.maximum(np.searchsorted(d.rt.to_numpy(), t, side="right") - 1, 0)] < 10
        one = [(gap - gap.rolling(int(30 / FINE), min_periods=50).mean()).fillna(0).to_numpy(), (x - lm(d, t - .2)) * 1e4, (x - lm(d, t - 1)) * 1e4, imb(d)]
        X += [np.where(fresh, np.clip(v, -20, 20), 0.0) for v in one]
    return np.column_stack(X)


def predict(P: "Prices", X: np.ndarray, t: np.ndarray, mem: dict) -> np.ndarray:
    """Expected log move of spot over the next second. Ridge regression refitted every minute on finished seconds only;
    mem carries the sums from earlier hours. No prediction before 5 minutes of data."""
    k = X.shape[1]
    A, b, n = np.array(mem.get("A", np.zeros((k, k)))), np.array(mem.get("b", np.zeros(k))), mem.get("n", 0)
    if A.shape != (k, k):
        A, b, n = np.zeros((k, k)), np.zeros(k), 0
    y = np.log(P.live(t + 1) / P.live(t)) * 1e4
    ok = np.isfinite(y) & np.isfinite(X).all(axis=1)
    out, step, ahead = np.zeros(len(t)), int(60 / FINE), int(round(1 / FINE)) + 1
    for i in range(0, len(t), step):
        if n >= 3000:
            w = np.linalg.solve(A + 10 * np.eye(k), b)
            out[i:i + step] = np.nan_to_num(np.clip(X[i:i + step] @ w, -5, 5))
        a, z = max(i - ahead, 0), max(min(i + step, len(t)) - ahead, 0)      # targets that are complete when the next minute starts
        q = np.arange(a, z)[ok[a:z]]
        A, b, n = A + X[q].T @ X[q], b + X[q].T @ y[q], n + len(q)
    mem.update(A=A.tolist(), b=b.tolist(), n=int(n))
    e = np.isfinite(y) & (out != 0)
    mem["explained"] = round(float(1 - ((y[e] - out[e]) ** 2).sum() / (y[e] ** 2).sum()), 4) if e.any() else None
    return out * 1e-4


# ------------------------------------------------------------------ recorded hour
def read_hour(root: Path, day: str, hh: str) -> tuple[list, pd.DataFrame, dict, pd.DataFrame]:
    def jl(name):
        out = []
        for f in root.glob(f"{day}/{hh}_{name}.jsonl.gz"):
            try:
                with gzip.open(f, "rt", encoding="utf-8") as g:
                    for line in g:
                        out.append(json.loads(line))
            except (EOFError, ValueError):
                pass                                      # the hour still being written ends inside a gzip member
        return out
    ms = {}
    for m in jl("markets"):
        if m.get("kind"):
            ms[m["condition_id"]] = m
    ids = {}
    for f in root.glob("assets*.jsonl"):
        for line in f.open(encoding="utf-8"):
            x = json.loads(line)
            ids[x["tok"]] = x["token_id"]
    first, second = {m["tokens"][0]: c for c, m in ms.items()}, {m["tokens"][1]: c for c, m in ms.items()}
    b = pd.concat([pq.read_table(f, columns=["rt", "ts_ms", "tok", "kind", "side", "price", "size", "best_bid", "best_ask"]).to_pandas()
                   for f in sorted(root.glob(f"{day}/{hh}_book_*.parquet"))], ignore_index=True)
    b["token"] = b.tok.map(ids)
    b["price"] = b.price.astype(float).round(4)
    books = {}
    tr = b[b.kind == 2].copy()                            # trades, all on the first outcome's scale: sell = hits its bids
    on2 = tr.token.isin(second)
    tr["cid"] = tr.token.map(first).fillna(tr.token.map(second))
    tr["sell"] = (tr.side == 1) ^ on2
    tr["px"] = np.where(on2, 1 - tr.price, tr.price).round(4)
    tr = tr[tr.cid.notna()].drop_duplicates(["cid", "ts_ms", "sell", "px", "size"]).sort_values("ts_ms", kind="stable")
    tg = dict(tuple(tr.groupby("cid")))
    bk = b[(b.kind != 2) & b.token.isin(first)].sort_values("ts_ms", kind="stable")
    for tok, g in bk.groupby("token"):
        c = first[tok]
        d = g[(g.kind == 0) & (g.best_ask > 0)]
        lv = {(int(s), float(p)): (x.ts_ms.to_numpy() / 1000, x["size"].to_numpy(float)) for (s, p), x in g.groupby(["side", "price"])}
        t = tg.get(c)
        books[c] = dict(bt=d.ts_ms.to_numpy() / 1000, bb=d.best_bid.to_numpy(float).round(4), ba=d.best_ask.to_numpy(float).round(4), lv=lv,
                        tr=[] if t is None else list(zip(t.ts_ms / 1000, t.sell, t.px.astype(float), t["size"].astype(float))))
    spot, feeds = pd.DataFrame(jl("spot")), pd.DataFrame(jl("feeds"))
    # Spot rows carry this machine's clock, book rows the exchange's. Put both on the exchange clock (0.05 s = normal network delay);
    # a slow local clock would otherwise show Bitcoin moves before they happened.
    live = b[b.kind == 0]
    off = float((live.rt - live.ts_ms / 1000).quantile(.05)) - .05
    spot["rt"] = spot.rt - off
    if "bq" not in spot:
        spot["bq"] = spot["aq"] = 1.0                     # first recorder version: no sizes
    if len(feeds):
        feeds["rt"] = feeds.rt - off
    print(f"{day}{hh}: machine clock minus exchange clock {off:+.2f} s", flush=True)
    return list(ms.values()), spot, books, feeds


def level(b: dict, side: int, p: float, t: float) -> float:
    x = b["lv"].get((side, p))
    if x is None:
        return 0.0
    i = np.searchsorted(x[0], t, side="right") - 1
    return float(x[1][i]) if i >= 0 else 0.0


def winners(h: Http, ms: list) -> dict:
    """condition id -> 1.0 / 0.0 for the first outcome, settled markets only."""
    out = {}

    def one(slug):
        try:
            return h.get(GAMMA_API + "/events", {"slug": slug}, limiter="gamma") or []
        except Exception:
            return []
    with ThreadPoolExecutor(8) as ex:
        for evs in ex.map(one, sorted({m["event_slug"] for m in ms})):
            for ev in evs:
                for m in ev.get("markets") or []:
                    p = json.loads(m.get("outcomePrices") or "[]")
                    if m.get("closed") and sorted(map(float, p)) == [0.0, 1.0]:
                        out[(m.get("conditionId") or "").lower()] = float(p[0])
    return out


def simulate(ms: list, books: dict, F: dict, grid: np.ndarray, win: dict, st: dict, prm: dict, mv: dict | None = None) -> tuple[list, list]:
    """One hour of one account. st = {"cash", "pos": {cid: [first, second, cost, kind, end, slug]}}; returns (fills, settled markets)."""
    fills, done = [], []
    pos, delay, step = st["pos"], prm["delay"], prm.get("step", STEP)
    size, max_net, skew, pull = prm.get("size", SIZE), prm.get("max_net", MAX_NET), prm.get("skew", 0.0), prm.get("pull", 0.0)
    one, hold = int(round(1 / step)), int(round(2 / step))
    over, twin = prm.get("overcommit", False), prm.get("twin", False)      # paper_levels.py only
    until = {m["condition_id"]: [-1, -1] for m in ms}     # q2_pull: no order on this side before this step
    M = [m for m in sorted(ms, key=lambda x: x["end_ts"]) if m["condition_id"] in F and m["kind"] in prm.get("kinds", FAST + SLOW)]
    O = {m["condition_id"]: ([], []) for m in M}          # resting orders per side: [price, left, ahead, active from, cancelled at]
    ptr = {c: 0 for c in O}
    top = {m["condition_id"]: np.searchsorted(books[m["condition_id"]]["bt"], grid, side="right") - 1 for m in M}
    cost_of = lambda side, p: p if side == 0 else 1 - p
    res = 0.0                                             # cash reserved by resting orders

    def settle(t):
        for c in [c for c, x in pos.items() if x[4] + 120 <= t and c in win]:
            y, n, cost, kind, end, slug = pos.pop(c)
            pay = y * win[c] + n * (1 - win[c])
            st["cash"] += pay
            done.append([datetime.fromtimestamp(end, timezone.utc).strftime("%Y-%m-%dT%H:%M"), kind, slug, round(y, 2), round(n, 2), round(pay - cost, 4)])
    settle(grid[0])
    for k, t in enumerate(grid):
        if k % int(30 / step) == 0:
            settle(t)
        for m in M:
            c = m["condition_id"]
            f, od = F[c][k], O[c]
            if f != f and not od[0] and not od[1]:
                continue
            b = books[c]
            # 1. trades since the last step against the orders that were live at that moment
            tr, i = b["tr"], ptr[c]
            while i < len(tr) and tr[i][0] <= t:
                tt, sell, px, q = tr[i]
                i += 1
                side = 0 if sell else 1
                for o in od[side]:
                    if not o[3] <= tt < o[4] or o[1] <= 0:
                        continue
                    if o[2] is None:
                        o[2] = level(b, side, o[0], o[3])
                    d = (o[0] - px) if side == 0 else (px - o[0])
                    if d < -1e-9:
                        continue
                    if d > 1e-9:
                        x = min(o[1], q)
                    else:
                        o[2] = min(o[2], level(b, side, o[0], tt - .001))
                        x = min(o[1], max(q - o[2], 0.0))
                        o[2] = max(o[2] - q, 0.0)
                    if over:                              # no cash is reserved across markets: closing shares are free, new ones need cash
                        q0 = pos.get(c)
                        x = min(x, (q0[1 - side] if q0 else 0.0) + max(st["cash"], 0.0) / cost_of(side, o[0]))
                    x = math.floor(x * 100 + 1e-6) / 100
                    if x <= 0:
                        continue
                    pc = cost_of(side, o[0])
                    o[1] -= x
                    res -= pc * x
                    p = pos.setdefault(c, [0.0, 0.0, 0.0, m["kind"], m["end_ts"], m["slug"]])
                    p[side] += x
                    p[2] += pc * x
                    st["cash"] -= pc * x
                    z = min(p[0], p[1])
                    if z > 0:                             # merge pairs: $1 back, the profit stays in the market's cost
                        p[0] -= z; p[1] -= z; p[2] -= z
                        st["cash"] += z
                    j = min(k + int(10 / step), len(grid) - 1)
                    f0, f1 = F[c][max(k - 1, 0)], F[c][j]
                    fills.append([c, m["kind"], side, tt, pc, x, f0 if side == 0 else 1 - f0, f1 if side == 0 else 1 - f1])
            ptr[c] = i
            # 2. drop finished orders
            for side in (0, 1):
                keep = []
                for o in od[side]:
                    if o[1] <= 1e-9 or o[4] <= t:
                        res -= cost_of(side, o[0]) * max(o[1], 0)
                    else:
                        keep.append(o)
                od[side][:] = keep
            # 3. decide
            j = top[c][k]
            bb, ba = (b["bb"][j], b["ba"][j]) if j >= 0 and t - b["bt"][j] < 600 else (np.nan, np.nan)
            p = pos.get(c)
            net = p[0] - p[1] if p else 0.0
            if twin and (w := pos.get(m.get("twin"))):
                net += w[0] - w[1]                        # both markets on the same level count as one position
            if f == f and "blend" in prm and bb == bb and 0 < ba - bb <= .1:
                f = (1 - prm["blend"]) * f + prm["blend"] * (bb + ba) / 2
            base = prm["edge"] + (prm["move"] * math.sqrt(delay) * mv[c][k] if "move" in prm and f == f else 0.0)
            if pull and k >= one and F[c][k] == F[c][k] and F[c][k - one] == F[c][k - one]:
                df = F[c][k] - F[c][k - one]
                if abs(df) > pull:
                    until[c][0 if df < 0 else 1] = k + hold
            tk = float(m.get("tick") or .01)
            for side in (0, 1):
                want = None
                edge = max(base + skew * (net if side == 0 else -net) / 20, .005)
                if f == f and bb == bb and bb < ba and k >= until[c][side]:
                    x = (math.floor((f - edge) / tk + 1e-6) if side == 0 else math.ceil((f + edge) / tk - 1e-6)) * tk
                    x = round(min(x, ba - tk) if side == 0 else max(x, bb + tk), 4)
                    if LO <= cost_of(side, x) <= HI and (net if side == 0 else -net) + size <= max_net + 1e-9:
                        want = x
                cur = next((o for o in od[side] if o[4] == math.inf), None)
                if cur is not None:
                    away = (f - cur[0]) if side == 0 else (cur[0] - f)
                    if want is not None and abs(cur[0] - want) < 1e-9 or (want is not None and edge * .75 <= away <= edge + .015):
                        continue                          # still a good price: keep the place in the queue
                    cur[4] = t + delay
                if want is None or (cur is None and od[side]):
                    continue                              # nothing to quote, or an old order is still being cancelled
                if cur is not None:
                    continue                              # the new order goes in once the cancel has landed
                need = cost_of(side, want) * size
                if over:
                    opp = p[1 - side] if p else 0.0
                    if cost_of(side, want) * max(size - opp, 0) + sum(cost_of(s, o[0]) * o[1] for s in (0, 1) for o in od[s]) > st["cash"] + opp + 1e-9:
                        continue
                elif need > st["cash"] - res + 1e-9:
                    continue
                ta = t + delay
                jj = np.searchsorted(b["bt"], ta, side="right") - 1
                if (side == 0 and b["ba"][jj] <= want + 1e-9) or (side == 1 and b["bb"][jj] >= want - 1e-9):
                    continue                              # post-only: it would cross the book when it arrives
                od[side].append([want, size, None, ta, math.inf])
                res += need
    settle(grid[-1] + 1)
    return fills, done


# ------------------------------------------------------------------ hourly job
_CTX: tuple = ()


def _init(ctx: tuple) -> None:
    global _CTX
    _CTX = ctx


def _one(name: str, s: dict) -> tuple:
    ms, books, FF, fine, every, win, MV = _CTX
    prm = VARIANTS[name]
    x = prm.get("step", STEP)
    fl, dn = simulate(ms, books, FF[x, "pred" in prm], fine[::every[x]], win, s, prm, MV[x])
    return fl, dn, s


def run_all(ctx: tuple, start: dict) -> dict:
    """Every account on the same data, in parallel (they share nothing). Two processes on Windows, one per core on GitHub."""
    how = "fork" if "fork" in multiprocessing.get_all_start_methods() else "spawn"
    with ProcessPoolExecutor(os.cpu_count() if how == "fork" else 2, multiprocessing.get_context(how), _init, (ctx,)) as ex:
        job = {n: ex.submit(_one, n, s) for n, s in sorted(start.items(), key=lambda x: "step" not in VARIANTS[x[0]])}      # slowest first
        return {n: j.result() for n, j in job.items()}


def start_of(key: str) -> datetime:
    return datetime.strptime(key, "%Y%m%d%H").replace(tzinfo=timezone.utc)


def run_hour(key: str, roots: list, out: Path, http: Http) -> None:
    """Replay one hour. A recorder hand-over splits an hour into parts: they are replayed one after the other, without overlap."""
    day, hh = key[:8], key[8:]
    d = out / "paper_btc_500"
    d.mkdir(parents=True, exist_ok=True)
    sf = d / "state.json"
    state = json.loads(sf.read_text()) if sf.exists() else {"started": key, "acc": {}}
    parts = [read_hour(r, day, hh) for r in roots if list(r.glob(f"{day}/{hh}_book_*.parquet"))]
    parts = sorted((x for x in parts if len(x[1]) and any(len(b["bt"]) for b in x[2].values())), key=lambda x: (len(x[3]) == 0, x[1].rt.min()))      # parts with the extra feeds first
    a = int(start_of(key).timestamp())
    done_to, led, mkt = float(a), [], []
    for ms, spot, books, feeds in parts:
        t0 = time.time()
        for m in ms:
            if m["kind"].startswith("above"):
                m["K"] = float(re.search(r"above \$?([\d,]+(?:\.\d+)?)", m["question"]).group(1).replace(",", ""))
        ms = [m for m in ms if m["condition_id"] in books and len(books[m["condition_id"]]["bt"])]
        books = {m["condition_id"]: books[m["condition_id"]] for m in ms}
        lo = max(done_to, min(x["bt"][0] for x in books.values()) + 5, spot.rt.min())
        hi = min(a + 3600, max(x["bt"][-1] for x in books.values()))
        if hi - lo < 60:
            continue
        done_to = hi
        fine = math.ceil(lo) + FINE * np.arange(int((hi - math.ceil(lo)) / FINE))
        P = Prices(a, a + 3600, spot)
        G = {m["condition_id"]: fair(P, m, fine - .1, True) for m in ms}      # 0.1 s to receive and compute
        up = predict(P, features(spot, feeds, fine - .1), fine - .1, state.setdefault("pred", {}))
        every = {x: max(1, int(round(x / FINE))) for x in {p.get("step", STEP) for p in VARIANTS.values()}}
        FF = {(x, q): {c: (np.clip(g[0] + g[1] * up, .001, .999) if q else g[0])[::e] for c, g in G.items()} for x, e in every.items() for q in (False, True)}
        MV = {x: {c: g[2][::e] for c, g in G.items()} for x, e in every.items()}
        grid, F = fine[::every[STEP]], FF[STEP, False]
        held = {x[6] for s in state["acc"].values() for x in s["pos"].values()}
        win = winners(http, [{"event_slug": s} for s in held | {m["event_slug"] for m in ms if m["end_ts"] < a + 3600}])
        ev = {m["condition_id"]: m["event_slug"] for m in ms}
        fq = {c: next(iter(x[~np.isnan(x)][-1:]), np.nan) for c, x in F.items()}      # last fair price of the part, values open shares
        n = 0
        old = {v: state["acc"].get(v, {"cash": BANK, "pos": {}}) for v in VARIANTS}
        res = run_all((ms, books, FF, fine, every, win, MV), {v: {"cash": o["cash"], "pos": {c: list(x[:6]) for c, x in o["pos"].items()}} for v, o in old.items()})
        for name in VARIANTS:
            slug_of = {c: x[6] for c, x in old[name]["pos"].items()} | ev
            fl, dn, s = res[name]
            n += len(fl)
            val = sum(x[0] * f + x[1] * (1 - f) if (f := fq.get(c, np.nan)) == f else max(x[2], 0.0) for c, x in s["pos"].items())
            state["acc"][name] = {"cash": round(s["cash"], 6), "pos": {c: [*x, slug_of.get(c, "")] for c, x in s["pos"].items()}}
            q = sum(x[5] for x in fl)
            mark = lambda i: round(100 * sum((x[i] - x[4]) * x[5] for x in fl if x[i] == x[i]) / q, 2) if q else 0.0
            led.append([key, name, round(len(grid) * STEP / 3600, 3), len(fl), round(sum(x[4] * x[5] for x in fl), 2), mark(6), mark(7), len(dn),
                        round(sum(x[5] for x in dn), 4), len(s["pos"]), round(s["cash"], 2), round(val, 2), round(s["cash"] + val, 2)])
            mkt += [[name, *x] for x in dn]
        print(f"{key}: {len(ms)} markets, {len(grid) * STEP / 60:.0f} min, {n} fills, {time.time() - t0:.0f} s | {MAIN} equity "
              f"{next(x[12] for x in led[::-1] if x[1] == MAIN)}, next-second move explained {state['pred'].get('explained')}", flush=True)
    for f, head, data in (("ledger.csv", "hour,account,hours,fills,bought_usd,edge_at_fill_c,edge_10s_later_c,settled,settled_pnl,open,cash,open_value,equity", led),
                          ("markets.csv", "account,end,kind,market,first_left,second_left,pnl", mkt)):
        new = not (d / f).exists()
        with (d / f).open("a", newline="", encoding="utf-8") as g:
            w = csv.writer(g)
            if new:
                w.writerow(head.split(","))
            w.writerows(data)
    state["last"] = key
    sf.write_text(json.dumps(state))
    report(d)


def report(d: Path) -> None:
    if not (d / "ledger.csv").exists():
        return
    l = pd.read_csv(d / "ledger.csv", dtype={"hour": str})
    m = pd.read_csv(d / "markets.csv") if (d / "markets.csv").exists() else pd.DataFrame()
    L = [f"# Bitcoin fair-price paper account, ${BANK:g}", "", f"No real orders. Hours {l.hour.min()} to {l.hour.max()} UTC. `{MAIN}` is the declared test; the others show "
         "how the result depends on the distance from the fair price and on the order delay.", "",
         "| Account | Hours | Fills | Bought $ | Profit $ | Worst drop $ | Edge at fill c | 10 s later c | Days up |", "|---|---|---|---|---|---|---|---|---|"]
    for n in VARIANTS:
        x = l[l.account == n]
        if len(x):
            e = pd.concat([pd.Series([BANK]), x.equity])
            w = x.bought_usd.clip(lower=1e-9)
            day = x.groupby(x.hour.str[:8]).equity.last().diff().fillna(x.groupby(x.hour.str[:8]).equity.last().iloc[0] - BANK)
            L.append(f"| {n} | {x.hours.sum():.1f} | {x.fills.sum()} | {x.bought_usd.sum():,.0f} | {x.equity.iloc[-1] - BANK:+.2f} | {(e.cummax() - e).max():.2f} | "
                     f"{(x.edge_at_fill_c * w).sum() / w.sum():+.2f} | {(x.edge_10s_later_c * w).sum() / w.sum():+.2f} | {(day > 0).sum()}/{len(day)} |")
    if len(m):
        g = m[m.account == MAIN].groupby("kind").pnl.agg(["size", "sum"])
        L += ["", f"## {MAIN} by market type (settled)", "", "| Type | Markets | Profit $ |", "|---|---|---|"] + [f"| {k} | {r['size']:.0f} | {r['sum']:+.2f} |" for k, r in g.iterrows()]
    (d / "SCORECARD.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--local")
    ap.add_argument("--out", default=str(ROOT))
    ap.add_argument("--start", default="2026122203")
    ap.add_argument("--max", type=int, default=6)
    a = ap.parse_args()
    out, http, now = Path(a.out).resolve(), Http(), datetime.now(timezone.utc)
    if a.local:
        for k in sorted({f.parent.name + f.name[:2] for f in Path(a.local).glob("*/*_book_*.parquet")}):
            run_hour(k, [Path(a.local)], out, http)
        return
    sf = out / "paper_btc_500" / "state.json"
    last = json.loads(sf.read_text()).get("last", "") if sf.exists() else ""
    head = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.getenv("GITHUB_TOKEN") else {}
    r = requests.get(f"https://api.github.com/repos/{REPO}/releases", params={"per_page": 50}, headers=head, timeout=60)
    r.raise_for_status()
    A: dict = {}
    for rel in r.json():
        for x in rel["assets"]:
            p = x["name"].removesuffix(".tar").split("_")
            if x["name"].endswith(".tar") and p[0] == "btc" and len(p) == 4:
                A.setdefault(p[1] + p[2], []).append((x["name"], x["browser_download_url"]))
    n, work = 0, ROOT / "data" / "btc_work"
    for key in sorted(k for k in A if k >= a.start and k > last):
        if n >= a.max or now - start_of(key) < timedelta(hours=1, minutes=13):
            break
        shutil.rmtree(work, ignore_errors=True)
        roots = []
        for name, url in A[key]:
            dst = work / name[:-4]
            dst.mkdir(parents=True)
            with requests.get(url, stream=True, timeout=120) as q, open(work / name, "wb") as f:
                q.raise_for_status()
                for c in q.iter_content(1 << 20):
                    f.write(c)
            with tarfile.open(work / name) as z:
                z.extractall(dst, filter="data")
            (work / name).unlink()
            roots.append(dst / "recorder")
        run_hour(key, roots, out, http)
        n += 1
    shutil.rmtree(work, ignore_errors=True)
    print(f"{n} hours replayed", flush=True)


if __name__ == "__main__":
    main()
