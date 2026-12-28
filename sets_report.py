"""Scorecard of the range-set paper test, and the replay of each finished day with the backtest rule (rustbot/research/bot1_0xcac5/families/q4.py).

python sets_report.py DIR     reads state.json, log.csv, balance.csv; keeps replay.json; writes SCORECARD.md
"""
from __future__ import annotations

import csv
import json
import random
import sys
import time
from collections import defaultdict
from datetime import datetime
from pathlib import Path

import numpy as np

import sets_rule as R
from paper_sets import GAMMA, NY, Web, utc
from sets_account import AGE, BANK, CHEAP, COOL, DAY, FINISH, LAST_WAIT, LEAST, MERGE_WAIT, MOST, RULES, START_GAP, WAIT

LAG = 2
BACKTEST = {"A": 6.53, "B": 11.80, "C": 9.73, "D": 9.85}


def leg(tr: np.ndarray, y: int, pay: float) -> dict:
    a, b = tr[tr[:, 1] == y], tr[tr[:, 1] == 1 - y]
    return dict(b=a[:, [0, 2, 3]], s=b[:, [0, 2]], pay=pay)


def replay(markets: list, trades: dict, spot: list, res: dict, name: str, seed: int = 1, bank: float = BANK) -> float:
    """Profit of one day when every real trade counts as an offer. Same steps as q4.py with a wait of 4 hours and at most 20 shares."""
    rule, rng, end = RULES[name], random.Random(seed), markets[0]["end"]
    empty = np.empty((0, 4))
    M = {m["id"]: m for m in markets}
    T = {i: np.array(sorted(map(tuple, v)), float).reshape(-1, 4) if len(v) else empty for i, v in trades.items()}
    SP, vols = {}, {}
    for c in {m["coin"] for m in markets}:
        z = sorted(map(tuple, spot[c]))
        SP[c], vols[c] = (np.array([x[0] for x in z]), np.array([x[1] for x in z])), R.Vol()

    def price(c, t):
        a, b = SP[c]
        i = np.searchsorted(a, t, "right") - 1
        return float(b[i]) if i >= 0 and t - a[i] < 180 else None
    for m in markets:
        if m["kind"] == "above":
            for t, y, p, _ in T.get(m["id"], empty):
                vols[m["coin"]].add(t, p if y == 0 else 1 - p, m["lo"], price(m["coin"], t), end)
    S = [s | dict(L=[leg(T.get(i, empty), y, res[i] if y == 0 else 1 - res[i]) for i, y in s["legs"]]) for s in R.build(markets) if all(i in res for i, _ in s["legs"])]
    go = []
    for k, s in enumerate(S):
        L, pay = s["L"], s["pay"]
        if any(len(x["b"]) == 0 for x in L):
            continue
        t = np.unique(np.concatenate([x["b"][:, 0] for x in L]))
        t = t[t > end - DAY]
        cost, ok, PP, ZZ = np.zeros(len(t)), np.ones(len(t), bool), [], []
        for x in L:
            i = np.searchsorted(x["b"][:, 0], t, "right") - 1
            j = np.maximum(i, 0)
            p = x["b"][j, 1]
            ok &= (i >= 0) & (t - x["b"][j, 0] <= AGE)
            cost += p + R.fee(p)
            PP.append(p), ZZ.append(x["b"][j, 2])
        hit, nxt = ok & ((cost > pay) & (cost <= pay + .02) if rule["random"] else cost <= pay - START_GAP), 0
        for n in np.flatnonzero(hit):
            if t[n] < nxt or (rule["random"] and rng.random() > .25):
                continue
            nxt, cut = t[n] + COOL, max(0, cost[n] - (pay - START_GAP)) / len(L)
            go.append((t[n], k, [p[n] - cut for p in PP], max(LEAST, min(z[n] for z in ZZ))))
    used, cash, lock, total, pool, ready = defaultdict(float), bank, [], 0., defaultdict(float), []
    for t, k, lim, size in sorted(go, key=lambda z: z[:2]):
        s, L, pay = S[k], S[k]["L"], S[k]["pay"]
        if min(lim) <= .002:
            continue
        for z in [z for z in lock if z[0] <= t]:
            cash += z[1]
            lock.remove(z)
        for z in sorted((z for z in ready if z[0] + MERGE_WAIT <= t), key=lambda z: z[0]):       # Yes + No of the same market become $1
            ready.remove(z)
            for i, y in z[1]:
                pool[i, y] += z[2]
                m = min(pool[i, 0], pool[i, 1])
                pool[i, 0], pool[i, 1], cash = pool[i, 0] - m, pool[i, 1] - m, cash + m

        def fill(q, t0, top, first=False):
            b = L[q]["b"]
            i0, i1 = np.searchsorted(b[:, 0], t0 + LAG), np.searchsorted(b[:, 0], min(t + WAIT, end), "right")
            for i in i0 + np.flatnonzero(b[i0:i1, 1] + R.fee(b[i0:i1, 1]) <= top + 1e-9):
                left = b[i, 2] - used[s["legs"][q], i]
                if left < LEAST:
                    continue
                if first and rule["cheap"]:
                    x = b[i, 0] - 1
                    f = R.fair(s, price(s["coin"], x), vols[s["coin"]].at(x), x)
                    if f is None or f[q] - b[i, 1] < CHEAP:
                        continue
                return i, left
        f = [fill(q, t, lim[q] + R.fee(lim[q]), True) for q in range(len(L))]
        have = [q for q, v in enumerate(f) if v]
        if not have:
            continue
        miss, t0 = [q for q, v in enumerate(f) if not v], min(L[q]["b"][f[q][0], 0] for q in have)
        c = lambda q: L[q]["b"][f[q][0], 1] + R.fee(L[q]["b"][f[q][0], 1])
        room = pay - FINISH - sum(c(q) for q in have)
        for q in miss:
            f[q] = fill(q, t0, room - sum(lim[r] + R.fee(lim[r]) for r in miss if r != q))
        one = sum(c(q) for q, v in enumerate(f) if v)
        z = min([MOST, size] + [v[1] for v in f if v] + [cash / one])
        if z < LEAST:
            continue
        got, stop = -z * one, min(t + WAIT, end)
        for q, v in enumerate(f):
            if v:
                used[s["legs"][q], v[0]] += z
                b = L[q]["s"]
                i = np.searchsorted(b[:, 0], stop)
                got += z * (L[q]["pay"] if all(f) or i >= len(b) else 1 - b[i, 1] - R.fee(b[i, 1]))
        cash -= z * one
        if rule.get("merge") and all(f):
            ready.append((max(L[q]["b"][v[0], 0] for q, v in enumerate(f)), s["legs"], z))
        lock.append((end if all(f) else stop, z * one))
        total += got
    return float(total)


class Past(Web):
    def trades(self, i: str, since: float) -> list:
        out, cur = [], None
        while True:
            d = self.get("https://data-api.polymarket.com/v2/trades", condition=i, limit=1000, taker_only="true", **({"cursor": cur} if cur else {}))
            for x in d["data"]:
                y, p = R.side(x["outcome_index"], x["side"], float(x["price"]))
                out.append((x["timestamp"], y, p, float(x["size"])))
            cur = (d.get("pagination") or {}).get("next_cursor")
            if not cur or not d["data"] or d["data"][-1]["timestamp"] < since:
                return [x for x in out if x[0] >= since]

    def minutes(self, coin: str, end: float) -> list:
        out = []
        for a in (end - DAY - 7200, end - DAY - 7200 + 60000):
            out += [(x[0] / 1000 + 60, float(x[4])) for x in self.get("https://data-api.binance.vision/api/v3/klines", symbol=R.COINS[coin], interval="1m", startTime=int(a * 1000), endTime=int(end * 1000), limit=1000)]
        return sorted(set(out))

    def day(self, d) -> dict | None:
        M = [m for c in R.COINS for k in ("above", "price") for m in R.parse(self.event(c, k, d) or {}, c, closed=True)]
        res = self.results([m["id"] for m in M])
        if not M or len(res) < len(M):
            return None
        end = M[0]["end"]
        tr, sp = {m["id"]: self.trades(m["id"], end - DAY - 1800) for m in M}, {c: self.minutes(c, end) for c in R.COINS}
        return {n: round(float(np.mean([replay(M, tr, sp, res, n, seed) for seed in (range(1, 6) if RULES[n]["random"] else [1])])), 4) for n in RULES}


def spread(v: list) -> tuple:
    """Average and its 95% range, days drawn again 5,000 times."""
    v = np.array(v, float)
    g = np.random.default_rng(1)
    m = [g.choice(v, len(v)).mean() for _ in range(5000)]
    return float(v.mean()), float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def days_of(log: list, began: float, now: float) -> dict:
    """{noon: {account: profit}} for noons whose sets are all paid out and that the bot saw from the first to the last minute."""
    out = defaultdict(lambda: dict.fromkeys(RULES, 0.))
    for x in log:
        if x["what"] == "done":
            out[int(x["end"])][x["account"]] += float(x["profit"])
    return {e: v for e, v in sorted(out.items()) if began <= e - DAY + 600 and e < now}


def noons_between(a: float, b: float) -> list:
    out, d = [], datetime.fromtimestamp(a, NY).date()
    while (n := datetime(d.year, d.month, d.day, 12, tzinfo=NY).timestamp()) < b:
        if n > a:
            out.append(int(n))
        d = datetime.fromtimestamp(n + 90000, NY).date()
    return out


def scorecard(s: dict, log: list, rep: dict, now: float) -> str:
    acc, meta = s["engine"]["acc"], s["meta"]
    open_ends = {int(next(z["end"] for z in s["engine"]["sets"] if z["key"] == x["key"])) for a in acc.values() for x in a["sets"] if x["size"]}
    D = days_of(log, meta["began"], now)
    full = [n for n in noons_between(meta["began"] + DAY - 600, now - 3600) if n not in open_ends]
    live = {n: D.get(n, dict.fromkeys(RULES, 0.)) for n in full}
    own = {n: [d for d in full if n in acc and acc[n].get("began", 0) <= d - DAY + 600] for n in RULES}      # an account added later has fewer full days
    L = ["# Range sets, four paper accounts of $500", "", f"No real orders. Last update {utc(now)[:16]} UTC. Running since {utc(meta['began'])[:16]}, {len(full)} full days finished. "
         f"Hours with all prices: {meta['good'] / 3600:.1f}, without: {meta['bad'] / 3600:.1f}.", "",
         "A: set looks cheap. B: the same + first side 1c under the Binance fair price. C: random start + Binance rule. D: A + merging (Yes + No of the same market held in complete sets become $1 at once), added on 2026-12-24. Rules: sets_account.py, fixed on 2026-12-24.", "",
         "**C and D were stopped on 2026-12-28 at the owner's request.** They start no new sets; sets already bought run to their payout. Do not use their daily averages, or comparisons with them, after 2026-12-28.", "",
         "| Account | Finished profit $ | Average full day $ (95% range) | Same days in the backtest $ | Sets started | Bought something | Full sets | Single sides (cost $) | Offer gone | Cash $ | Open sets |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for n, a in acc.items():
        c, v = a["n"], [live[d][n] for d in own[n]]
        avg = "{:+.2f} ({:+.2f} to {:+.2f})".format(*spread(v)) if len(v) > 4 else f"{np.mean(v):+.2f}" if v else "-"
        r = [rep[str(d)][n] for d in own[n] if n in rep.get(str(d), {})]
        begun = c.get("full", 0) + c.get("single", 0) + sum(x["size"] > 0 and x["state"] != "hold" for x in a["sets"])
        L.append(f"| {n} | **{a['done']:+.2f}** | {avg} | {f'{np.mean(r):+.2f}' if r else '-'} (19 test days: {BACKTEST[n]:+.2f}) | {c.get('starts', 0)} | {begun} | {c.get('full', 0)} | {c.get('single', 0)} ({c.get('single_cost', 0):+.2f}) | {c.get('missed', 0)} | {a['cash']:.2f} | {sum(x['size'] > 0 for x in a['sets'])} |")
    m = acc.get("D", {}).get("n", {})
    L += ["", f"D merged ${m.get('merged', 0):.0f} in {m.get('merges', 0)} merges. The test counts a merge as free; each cent of real cost would take ${.01 * m.get('merges', 0):.2f} from D."]
    L += [""] if len(full) > 4 else []
    for q, x, y in (("Does the Binance filter help? B minus A", "B", "A"), ("Does the gap matter? B minus C", "B", "C"), ("Does merging help? D minus A", "D", "A")):
        both = [d for d in own[x] if d in own[y]]
        if len(both) > 4:
            L.append("- {}: {:+.2f} a day ({:+.2f} to {:+.2f}), {} days".format(q, *spread([live[d][x] - live[d][y] for d in both]), len(both)))
    L += ["", f"Decisions, fixed in advance: after 14 full days stop an account with zero or negative profit; after 45 full days an account passes when its whole 95% range is above zero. Now: {len(full)} full days."]
    if full:
        L += ["", "| Noon | " + " | ".join(f"{n} live | {n} backtest" for n in RULES) + " |", "|---" * (1 + 2 * len(RULES)) + "|"]
        for d in full[::-1][:21]:
            r = rep.get(str(d), {})
            L.append(f"| {utc(d)[:10]} | " + " | ".join((f"{live[d][n]:+.2f} | " + (f"{r[n]:+.2f}" if n in r else "-")) if d in own[n] else "- | -" for n in RULES) + " |")
    return "\n".join(L) + "\n"


def main(d: Path, web=None, now: float | None = None) -> None:
    now, web = now or time.time(), web or Past()
    if not (d / "state.json").exists():
        return
    s = json.loads((d / "state.json").read_text())
    log = list(csv.DictReader((d / "log.csv").open(encoding="utf-8"))) if (d / "log.csv").exists() else []
    f = d / "replay.json"
    rep = json.loads(f.read_text()) if f.exists() else {}
    for n in noons_between(s["meta"]["began"] + DAY - 600, now - 3600):
        if str(n) not in rep:
            try:
                r = web.day(datetime.fromtimestamp(n, NY).date())
            except Exception as err:  # noqa: BLE001 - tried again at the next report
                print("replay", utc(n), type(err).__name__, str(err)[:150], flush=True)
                continue
            if r:
                rep[str(n)] = r
    f.write_text(json.dumps(rep, indent=0))
    (d / "SCORECARD.md").write_text(scorecard(s, log, rep, now), encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
