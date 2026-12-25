"""Scorecard of the low-bid paper test. python low_report.py DIR   reads DIR/windows.jsonl, writes DIR/SCORECARD.md"""
from __future__ import annotations

import json
import random
import statistics
import sys
import time
from collections import defaultdict
from pathlib import Path

import low_rule as R

ENOUGH, HALF, DAYS = 100, 0.5, 14


def table(rows: list, ahead, size: float) -> dict:
    """Money of a set of settled windows. `ahead(row)` gives the shares ahead of us on (Up, Down)."""
    day = defaultdict(lambda: [0.0, 0.0])
    pairs = singles = won = 0
    for r in rows:
        x = R.result(r["vol"], ahead(r), r["up_won"], size)
        d = day[(r["s"] + 300) // 86400]
        d[0] += x["cost"]
        d[1] += x["pnl"]
        both, one = x["up"] > 0 and x["down"] > 0, (x["up"] > 0) != (x["down"] > 0)
        pairs += both
        singles += one
        won += one and x["pnl"] > 0
    cost, pnl = sum(d[0] for d in day.values()), sum(d[1] for d in day.values())
    o = dict(n=len(rows), days=len(day), pairs=pairs, singles=singles, won=won, cost=cost, pnl=pnl, ret=pnl / cost if cost else None, lo=None, hi=None)
    if len(day) >= 5 and cost:
        rng, v, z = random.Random(1), list(day.values()), []
        for _ in range(4000):
            k = rng.choices(v, k=len(v))
            c = sum(a[0] for a in k)
            z.append(sum(a[1] for a in k) / c if c else 0.0)
        z.sort()
        o["lo"], o["hi"] = z[100], z[3899]
    return o


def line(name: str, t: dict) -> str:
    p = "-" if t["ret"] is None else f"{t['ret']:+.1%}"
    g = "after 5 days" if t["lo"] is None else f"{t['lo']:+.0%} to {t['hi']:+.0%}"
    return f"| {name} | {t['n']} | {t['pairs']} | {t['singles']} ({t['won']}) | ${t['cost']:.2f} | ${t['pnl']:+.2f} | {p} | {g} |"


def verdict(share: float | None, n: int, main: dict) -> str:
    if n < ENOUGH:
        return f"Too early: {n} windows raced, at least {ENOUGH} needed for the first look."
    if share < HALF:
        return f"Queue rule FAILS so far: both bids are near the front in {share:.0%} of windows (needed: {HALF:.0%})."
    if main["days"] < DAYS:
        return f"Queue rule holds so far ({share:.0%} of windows). Money: wait for {DAYS} settled days, now {main['days']}."
    if main["hi"] is not None and main["hi"] < 0:
        return "Money FAILS: the whole 95% range is below zero. Stop."
    if main["lo"] is not None and main["lo"] > 0:
        return "Queue rule holds and the whole 95% range of the money is above zero. Next step is the owner's decision."
    return "Queue rule holds. Money is not proven either way."


def build(rows: list) -> str:
    raced = [r for r in rows if r.get("ahead")]
    kept = [r for r in raced if r["state"] == "kept"]
    done = [r for r in raced if "vol" in r]
    dk = [r for r in done if r["state"] == "kept"]
    share = len(kept) / len(raced) if raced else None
    main = table(dk, lambda r: r["ahead"], R.SIZE)
    o = ["# Low bids on both sides, Bitcoin 5-minute windows: paper test", "",
         f"Updated {time.strftime('%d %b %Y %H:%M', time.gmtime())} UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.",
         f"Both bids are kept only if at most {R.LIMIT:.0f} shares wait ahead on each side when our order arrives.", "", f"**{verdict(share, len(raced), main)}**", "", "## Queue race", ""]
    if raced:
        o += ["| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |", "|---|---|---|---|---|"]

        def race(name, v):
            v = [max(x) for x in v if x]
            if v:
                o.append(f"| {name} | {len(v)} | {statistics.median(v):,.0f} | {sum(x <= 100 for x in v) / len(v):.0%} | {sum(x <= 1000 for x in v) / len(v):.0%} |")
        race("**as measured (round trip + 0.05 s)**", [r["ahead"] for r in raced])
        for d in ("0.0", "0.1", "0.25", "0.5", "1.0", "2.0", "4.0"):
            race(f"{d} s after sending", [r["delays"].get(d) for r in raced])
        med = lambda k: statistics.median([r[k] for r in raced if r.get(k) is not None] or [float("nan")])
        o += ["", f"Middle values: round trip {med('trip') * 1000:.0f} ms, order sent {med('send'):.1f} s after the 5-minute mark, our clock is {med('skew') * 1000:.0f} ms behind the exchange (corrected).",
              f"Queue read from the live book in {sum(r.get('src') == 'ws' for r in raced)} windows, from a later HTTP look in {sum(r.get('src') == 'http' for r in raced)}.", ""]
    st = defaultdict(int)
    for r in rows:
        st[r["state"]] += 1
    o += [("Windows: " + ", ".join(f"{k} {v}" for k, v in sorted(st.items())) + "." ) if st else "No windows yet.", "", "## Money (settled windows)", "",
          "| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |", "|---|---|---|---|---|---|---|---|",
          line("**Main: kept windows, 50 shares**", main), line("Main with 5 shares", table(dk, lambda r: r["ahead"], 5)),
          line("Every window, real place in the queue", table(done, lambda r: r["ahead"], R.SIZE)),
          line("Every window, always first (ideal, not reachable)", table(done, lambda r: (0, 0), R.SIZE)), "",
          "Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).",
          "A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.",
          "Our own order would also change the market a little; that is not modelled.", ""]
    return "\n".join(o)


if __name__ == "__main__":
    d = Path(sys.argv[1])
    f = d / "windows.jsonl"
    rows = [json.loads(x) for x in f.read_text().splitlines()] if f.exists() else []
    (d / "SCORECARD.md").write_text(build(rows), encoding="utf-8")
    print("scorecard:", len(rows), "windows")
