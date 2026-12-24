"""B2: replays the recorded books of linked pairs and measures the gaps by gaps/B2_linked_rules.md.
python -m gaps.b2_report [folder]   (default data/linked)
python -m gaps.b2_report merge a.parquet b.parquet ...   one result out of several runs"""
import heapq
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import NamedTuple

import duckdb
import numpy as np
import pandas as pd

ROOT, DELAYS, MIN = Path(__file__).resolve().parents[1], (1, 5, 30), 5.0


class Pair(NamedTuple):
    n: int
    a: str          # YES token of A
    b: str          # YES token of B
    ra: float
    rb: float


def buy_both(asks_b, bids_a, ra, rb, usd=None):
    """YES B at its asks plus NO A at 1 - the YES bids of A, level by level while a pair costs less than $1. Returns (shares, dollars)."""
    x, y = sorted(asks_b.items()), sorted(((1 - p, s) for p, s in bids_a.items()))
    i = j = 0
    n = cost = 0.0
    sx, sy = (x[0][1] if x else 0), (y[0][1] if y else 0)
    while i < len(x) and j < len(y):
        p, q = x[i][0], y[j][0]
        each = p + q + rb * p * (1 - p) + ra * q * (1 - q)
        if each >= 1 - 1e-9 or (usd is not None and cost >= usd - 1e-9):
            break
        k = min(sx, sy) if usd is None else min(sx, sy, (usd - cost) / each)
        n, cost, sx, sy = n + k, cost + k * each, sx - k, sy - k
        if sx <= 1e-9:
            i += 1
            sx = x[i][1] if i < len(x) else 0
        if sy <= 1e-9:
            j += 1
            sy = y[j][1] if j < len(y) else 0
    return (n, cost) if n >= MIN - 1e-9 else (0, 0)


def replay(rows, dead, pairs, end_ms):
    """rows: (ms, token, kind, side, price, size) in time order; dead: (token, from_ms, to_ms) without a trustworthy book."""
    book, by, openg, out, timers = {}, defaultdict(list), {}, [], []
    for p in pairs:
        by[p.a].append(p)
        by[p.b].append(p)
    stops = sorted((f, t) for t, f, _ in dead)
    si = 0

    def now(p, usd=None):
        a, b = book.get(p.a), book.get(p.b)
        return None if a is None or b is None else buy_both(b["SELL"], a["BUY"], p.ra, p.rb, usd)

    def close(p, ms, cut):
        g = openg.pop(p.n)
        g["seconds"], g["cut"] = (ms - g["start_ms"]) / 1000, cut

    def check(p, ms):
        v = now(p)
        if v is None:
            if p.n in openg:
                close(p, ms, True)
        elif v[0] and p.n not in openg:
            w = now(p, 100)
            g = dict(pair=p.n, start_ms=ms, seconds=None, cut=None, shares=v[0], cost=v[1], profit=v[0] - v[1], best=v[0] - v[1], cost_100=w[1], profit_100=w[0] - w[1],
                     **{f"left_{d}s": None for d in DELAYS}, **{f"left100_{d}s": None for d in DELAYS})
            openg[p.n] = g
            out.append(g)
            for d in DELAYS:
                heapq.heappush(timers, (ms + d * 1000, len(out) - 1, d, p))
        elif v[0]:
            openg[p.n]["best"] = max(openg[p.n]["best"], v[0] - v[1])
        elif p.n in openg:
            close(p, ms, False)

    def due(ms):
        """Later prices and lost lines up to, but not including, this moment."""
        nonlocal si
        while (timers and timers[0][0] < ms) or (si < len(stops) and stops[si][0] < ms):
            if si < len(stops) and stops[si][0] < ms and (not timers or stops[si][0] <= timers[0][0]):
                at, tok = stops[si]
                si += 1
                book[tok] = None
                for p in by[tok]:
                    check(p, at)
            else:
                _, k, d, p = heapq.heappop(timers)
                v, w = now(p), now(p, 100)
                if v is not None:
                    out[k][f"left_{d}s"], out[k][f"left100_{d}s"] = v[0] - v[1], w[0] - w[1]

    i, n = 0, len(rows)
    while i < n:
        ms, touched, fresh = rows[i][0], set(), set()
        due(ms)
        while i < n and rows[i][0] == ms:
            _, tok, kind, side, p, s = rows[i]
            if kind == "snapshot":
                if tok not in fresh:
                    fresh.add(tok)
                    book[tok] = {"BUY": {}, "SELL": {}}
                book[tok][side][p] = s
            elif book.get(tok) is not None:
                if s:
                    book[tok][side][p] = s
                else:
                    book[tok][side].pop(p, None)
            touched.add(tok)
            i += 1
        for p in {p for t in touched for p in by[t]}:
            check(p, ms)
    due(end_ms + 1)
    for p in [p for p in pairs if p.n in openg]:
        close(p, end_ms, True)
    return out


def join_cut(gaps, blind_s=600):
    """A gap that was open when the view was lost and is open again at the next view is one gap: its profit counts once, as first seen.
    So is a gap that two recorders saw at the same time."""
    out, last = [], {}
    for g in sorted(gaps, key=lambda g: g["start_ms"]):
        o = last.get(g["key"])
        late = (g["start_ms"] - o["start_ms"]) / 1000 - o["seconds"] if o else None        # below zero: seen by two recorders at once
        if o and (late < 0 or (o["cut"] and late <= blind_s)):
            end = (g["start_ms"] - o["start_ms"]) / 1000 + g["seconds"]
            if end >= o["seconds"]:
                o["seconds"], o["cut"] = end, g["cut"]
        else:
            last[g["key"]] = g
            out.append(g)
    return out


def cycle(folder):
    P = [json.loads(l) for l in open(folder / "pairs.jsonl", encoding="utf8")]
    con = duckdb.connect()
    con.execute("set enable_progress_bar=false; set memory_limit='2GB'")
    files = sorted(x.as_posix() for x in folder.glob("shard*/**/books_*.parquet"))
    if not files:
        return [], P, 0
    keep = {t for p in P if p["label"] != "REJECT" for t in (p["a"]["yes"], p["b"]["yes"])}
    rows = [r for r in con.execute(f"select recv_ms, token, kind, side, price, size from read_parquet({files}, file_row_number=true, filename=true) order by recv_ms, filename, file_row_number").fetchall() if r[1] in keep]
    g = sorted(x.as_posix() for x in folder.glob("shard*/**/gaps_*.parquet"))
    dead = con.execute(f"select token, from_ms, to_ms from read_parquet({g}) where reason <> 'change_before_snapshot'").fetchall() if g else []
    pairs = [Pair(i, p["a"]["yes"], p["b"]["yes"], p["a"]["rate"], p["b"]["rate"]) for i, p in enumerate(P)
             if p["label"] != "REJECT" and p["a"].get("exponent") in (None, 1) and p["b"].get("exponent") in (None, 1)]
    return replay(rows, dead, pairs, rows[-1][0]), P, (rows[-1][0] - rows[0][0]) / 3.6e6


def main(root):
    out, hours, seen = [], 0.0, {}
    for f in sorted(x for x in Path(root).glob("c_*") if (x / "pairs.jsonl").exists()):
        gaps, P, h = cycle(f)
        hours += h
        for p in P:
            seen[p["a"]["id"], p["b"]["id"]] = p["label"]
        for g in gaps:
            p = P[g["pair"]]
            end = max(datetime.fromisoformat(p[s]["end"].replace("Z", "+00:00")).timestamp() for s in "ab")
            out.append({**g, "cycle": f.name, "a": p["a"]["id"], "b": p["b"]["id"], "qa": p["a"]["q"], "qb": p["b"]["q"], "label": p["label"], "kind": p["kind"], "days": max(0, end - g["start_ms"] / 1000) / 86400,
                        "key": p["a"]["id"] + ">" + p["b"]["id"]})
    print(f"hours recorded {hours:.1f} | pairs watched", dict(Counter(seen.values())))
    if out:
        d = pd.DataFrame(join_cut(out))
        d["hours"] = hours
        d.to_parquet(Path(root) / "gaps.parquet")
        show(d)


def merge(files):
    """One result out of the gaps.parquet files of several runs."""
    d = pd.concat([pd.read_parquet(f) for f in files], ignore_index=True)
    print("files", len(files), "| hours recorded, overlaps counted twice:", round(sum(pd.read_parquet(f, columns=["hours"]).hours.iloc[0] for f in files), 1))
    show(pd.DataFrame(join_cut(d.to_dict("records"))))


def show(d):
    print("gaps", len(d))
    for lab in ("SAFE", "UNSURE"):
        x = d[d.label == lab]
        if x.empty:
            print(f"\n{lab}: no gap")
            continue
        q = x.seconds.quantile([.25, .5, .75]).round(1).tolist()
        print(f"\n{lab}: gaps {len(x)}, different pairs {x.key.nunique()}, seconds (quarter, half, three quarters) {q}, still open or cut {int(x.cut.sum())}")
        print(f"   cents per pair of shares, middle {(x.profit / x.shares * 100).median():.2f} | days until payout, middle {x.days.median():.0f}")
        for name, c in (("at once", ""), ("after 1 s", "_1s"), ("after 5 s", "_5s"), ("after 30 s", "_30s")):
            full, small = (x[("left" if c else "profit") + c], x[("left100" if c else "profit_100") + c])
            by = full.fillna(0).groupby(x.key).sum().sort_values(ascending=False)
            r = np.random.default_rng(7)
            b = [by.to_numpy()[r.integers(0, len(by), len(by))].sum() for _ in range(2000)]
            print(f"   {name:10s} gaps left {int((full.fillna(0) > 0).sum()):5d}, pairs {int((by > 0).sum()):4d} | profit ${full.sum():9.2f} [{np.quantile(b, .025):.2f}, {np.quantile(b, .975):.2f}] without best 3 pairs ${by.iloc[3:].sum():.2f}"
                  f" | at most $100 each ${small.sum():.2f} | unknown {int(full.isna().sum())}")
        once = x.left_5s.fillna(0).groupby(x.key).max().sort_values(ascending=False)
        print(f"   careful count, only the best gap of each pair, after 5 s: ${once.sum():.2f}, without best 3 pairs ${once.iloc[3:].sum():.2f} (an offer that flickers would otherwise count many times)")
        for k, y in x.groupby("kind"):
            print(f"   {k:9s} gaps {len(y)}, pairs {y.key.nunique()}, after 5 s ${y.left_5s.sum():.2f}")
        for _, y in x.sort_values("left_5s", ascending=False).drop_duplicates("key").head(12).iterrows():
            print(f"     ${y.left_5s if y.left_5s == y.left_5s else 0:.2f} after 5 s, {y.shares:.0f} shares for ${y.cost:.2f}, {y.seconds:.0f} s{' or more' if y.cut else ''}, {y.days:.0f} days | YES {y.qb[:75]} + NO {y.qa[:75]}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["merge"]:
        merge(sys.argv[2:])
    else:
        main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "data" / "linked")
