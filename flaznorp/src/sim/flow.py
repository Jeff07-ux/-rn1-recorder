"""Order flow of one market as an order on one side sees it, using events up to the moment asked for.

`against` is trade volume that hit our side of the book, `with` the volume that hit the other side. Moves are positive in our favour.
"""
from __future__ import annotations

from bisect import bisect_right
from collections import deque

WINDOWS = (1, 5, 30, 120)
FEATURES = (["spread", "touch_share", "depth_share", "own_touch", "since_against", "pulled_5", "added_5", "events_5", "trades_30"]
            + [f"against_{w}" for w in WINDOWS] + [f"with_{w}" for w in WINDOWS] + [f"move_{w}" for w in WINDOWS])


def flow_at(events: list[tuple], queries: list[tuple[float, int]]) -> list[list[float]]:
    """events as in sim.maker, in time order; queries are (time, side: 0 our bid, 1 our ask). Rows in the order of the queries."""
    out: list[list[float]] = [[]] * len(queries)
    levels: tuple[dict, dict] = ({}, {})
    trades: deque = deque()                              # (ts, side of the book that was hit, size), 120 s
    taken: deque = deque()                               # (ts, side, size removed (+) or added (-)) at the best price, 5 s
    changes: deque = deque()
    mt, mm = [], []
    last = [float("-inf"), float("-inf")]
    best: list = [None, None]
    nan = float("nan")

    def row(t: float, side: int) -> list[float]:
        for q, w in ((trades, 120), (taken, 5), (changes, 5)):
            while q and (q[0][0] if q is not changes else q[0]) <= t - w:
                q.popleft()
        own, opp = levels[side], levels[1 - side]
        b, a = best
        good = b is not None and a is not None
        ot, pt = (own.get(best[side], 0.0), opp.get(best[1 - side], 0.0)) if good else (0.0, 0.0)
        near = lambda s: sum(levels[s][p] for p in (sorted(levels[s], reverse=True)[:3] if s == 0 else sorted(levels[s])[:3]))
        do, dp = near(side), near(1 - side)
        vol = lambda s, w: sum(z for ts, k, z in trades if k == s and ts > t - w)
        hit5 = vol(side, 5)
        cut = sum(z for ts, k, z in taken if k == side and z > 0)
        now = mm[-1] if mm else nan
        sign = 1 if side == 0 else -1
        moves = []
        for w in WINDOWS:
            i = bisect_right(mt, t - w) - 1
            moves.append(sign * (now - mm[i]) if i >= 0 else nan)
        return [a - b if good else nan, ot / (ot + pt) if ot + pt else nan, do / (do + dp) if do + dp else nan, ot, min(t - last[side], 600.0),
                max(0.0, cut - hit5), -sum(z for ts, k, z in taken if k == side and z < 0), len(changes), sum(ts > t - 30 for ts, *_ in trades),
                *(vol(side, w) for w in WINDOWS), *(vol(1 - side, w) for w in WINDOWS), *moves]

    order = sorted(range(len(queries)), key=lambda i: queries[i][0])
    n = 0
    for ts, kind, side, price, size, b, a in events:
        while n < len(order) and queries[order[n]][0] < ts:
            out[order[n]] = row(*queries[order[n]])
            n += 1
        if n == len(order):
            break
        if kind == 2:
            hit = 1 - side
            trades.append((ts, hit, size))
            last[hit] = ts
            if len(trades) > 5000:
                while trades[0][0] <= ts - 120:
                    trades.popleft()
            continue
        if kind != 0 and kind != 1:
            continue
        p = round(price, 4)
        lv = levels[side]
        if best[side] is not None and abs(p - best[side]) < 1e-9:
            taken.append((ts, side, lv.get(p, 0.0) - size))
        elif best[side] is not None and size > 0 and (p > best[side] if side == 0 else p < best[side]):
            taken.append((ts, side, -size))
        while taken and taken[0][0] <= ts - 5:
            taken.popleft()
        changes.append(ts)
        while changes[0] <= ts - 5:
            changes.popleft()
        if size > 0:
            lv[p] = size
        else:
            lv.pop(p, None)
        if b is not None and a is not None and 0 < b < a < 1:
            best = [round(b, 4), round(a, 4)]
            m = (b + a) / 2
            if not mm or mm[-1] != m:
                mt.append(ts)
                mm.append(m)
        else:
            best = [None, None]
    for i in order[n:]:
        out[i] = row(*queries[i])
    return out


def busy(stamps: list[float], own: list[float], t: float, w: float) -> int:
    """How many entries of the sorted match-wide list fall in (t - w, t], without those of our own market."""
    f = lambda x: bisect_right(x, t) - bisect_right(x, t - w)
    return f(stamps) - f(own)
