"""Forward test of two changes to paper_twins.py, three paper accounts of $500 (2026-12-25, approved by the user). Paper only: no real orders, no secrets.

  L  the unchanged rules of paper_twins.py, started again with $500 as the comparison (the account paper_twins itself is full and goes on untouched)
  A  acts only on a gap that is at least 1 second old: a new gap is often one market moving first, and the old offer of the other one is about to disappear
  B  as A, and sends one side first (the one whose price has not changed for longer); the other side goes out only when the first has filled
Everything else is the same: buy at most .994, sell at least .997, every order LAG = 0.8 s late, the size shown, the same offer once per 30 s.

Rule, fixed before any of these hours was looked at: A is confirmed when, at the end of the twins (31 December 2026), it is ahead of L if all is sold at once, is still ahead without
the best three hours of the difference, and has fewer one-sided fills per attempt than L. Otherwise it is not confirmed. No setting is changed on the way.
Replays of 22 to 25 December chose the change; the forward test starts at START. Usage: python paper_twins_wait.py hourly [--out DIR] [--max N]"""
import argparse, collections, json, math
from pathlib import Path

import numpy as np
import pandas as pd

import paper_levels as P
import paper_maker as K
import paper_twins as W
from rn1bot.http import Http

NAME, START = "paper_twins_wait", "2026122512"
ACCOUNTS = {"L": dict(age=0.0, one_first=False), "A": dict(age=1.0, one_first=False), "B": dict(age=1.0, one_first=True)}
TEXT = {"L": "live rules", "A": "gap at least 1 s old", "B": "1 s old, one side first"}
LAG = W.LAG
LEDGER = "account hour hours attempts buys sells missed one_sided one_sided_cost bought closed_profit open_pairs open_cost cash equity_sold equity_at_end".split()
TRADES = "account hour t what coin side level wide narrow shares price profit".split()


def candidates(d: dict, lo: float, res: dict) -> tuple:
    """(grid, [(step, buy, key, wide, narrow, age of the gap in s)]): the moments at which paper_twins.play would look at a pair."""
    hi, B, ev = d["span"][1], d["books"], []
    g = np.arange(math.ceil(lo), hi - 2 * LAG - .1, W.STEP)
    if not len(g):
        return g, ev
    for w, m in W.twins([m for m in d["ms"] if m["condition_id"] in B], lo):
        k, bw, bn = f"{w['condition_id']}|{m['condition_id']}", B[w["condition_id"]], B[m["condition_id"]]
        (yb, ya), (nb, na) = ((np.where(i >= 0, b["bb"][i], np.nan), np.where(i >= 0, b["ba"][i], np.nan)) for b in (bw, bn) for i in [np.searchsorted(b["bt"], g, side="right") - 1])
        end = min([w["end_ts"], *(res[c][1] for c in k.split("|") if c in res)])
        ok = (yb > 0) & (ya < 1) & (nb > 0) & (na < 1) & (g < end)
        cost, back = ya + 1 - nb + W.fee(ya, w) + W.fee(nb, m), yb + 1 - na - W.fee(yb, w) - W.fee(na, m)
        for buy, hit in ((1, ok & (g < end - W.STOP) & (cost <= W.BUY + 1e-9)), (0, ok & (back >= W.SELL - 1e-9))):
            j = np.flatnonzero(hit)
            if len(j):
                start = np.maximum.accumulate(np.where(np.r_[True, ~hit[:-1]] & hit, np.arange(len(g)), 0))
                ev += [(int(x), buy, k, w, m, float(g[x] - g[start[x]])) for x in j]
    return g, sorted(ev, key=lambda z: z[:3])


def last_change(b: dict, yes: bool, buy: int, t: float) -> float:
    """When the price that this side of the pair needs last changed."""
    v = b["ba"] if yes == bool(buy) else b["bb"]
    a = i = int(np.searchsorted(b["bt"], t, side="right")) - 1
    while a > 0 and v[a - 1] == v[i]:
        a -= 1
    return float(b["bt"][a])


def together(a: tuple, b: tuple, buy: int, x: int, t: float, held: list | None) -> tuple:
    """Both sides at once, as in paper_twins.play. A side is (book, yes, limit, market). Returns ([(pairs, price, note)], single shares undone, their price, profit) or None."""
    look, back, side = (W.ask, W.bid, 1) if buy else (W.bid, W.ask, -1)
    got = []
    for bk, yes, lim, _ in (a, b):
        p, q = look(bk, yes, t + LAG)
        got.append((p, min(x, math.floor(q))) if (lim - p) * side >= -1e-9 else (lim, 0))
    (y, na), (o, nb) = got
    if not max(na, nb):
        return None
    x = min(na, nb)
    lots, extra = [(x, y + o + side * (W.fee(y, a[3]) + W.fee(o, b[3])), "")] if x else [], max(na, nb) - x
    if not extra:
        return lots, 0, 0.0, 0.0
    (bk, yes, _, mk), p, (bo, other, _, mo) = (a, y, b) if na > nb else (b, o, a)
    q, shown = look(bo, other, t + 2 * LAG)
    unit, z = p + q + side * (W.fee(p, mk) + W.fee(q, mo)), min(extra, math.floor(shown))
    if z > 0 and (unit <= W.FIX + 1e-9 if buy else unit >= held[1] / held[0]):
        lots.append((z, unit, " (second try)"))
        extra -= z
    q = back(bk, yes, t + 2 * LAG)[0]
    q = q if q == q else p - side * .01
    return lots, extra, q, (q - p) * extra * side - (W.fee(p, mk) + W.fee(q, mk)) * extra


def in_turn(a: tuple, b: tuple, buy: int, x: int, t: float, held: list | None) -> tuple | None:
    """The side with the older price first, the other one only after it has filled. Same result as `together`."""
    look, back, side = (W.ask, W.bid, 1) if buy else (W.bid, W.ask, -1)
    if last_change(a[0], a[1], buy, t) > last_change(b[0], b[1], buy, t):
        a, b = b, a
    p, q = look(a[0], a[1], t + LAG)
    f = min(x, math.floor(q)) if (a[2] - p) * side >= -1e-9 else 0
    if f < 1:
        return None                                               # nothing filled, the second order never goes out
    h, shown = look(b[0], b[1], t + 2 * LAG)
    unit = p + h + side * (W.fee(p, a[3]) + W.fee(h, b[3]))
    ok = h == h and (unit <= W.FIX + 1e-9 if buy else unit >= held[1] / held[0])
    z = min(f, math.floor(shown)) if ok else 0
    q = back(a[0], a[1], t + 3 * LAG)[0]
    q = q if q == q else p - side * .01
    return [(z, unit, "")] if z else [], f - z, q, (q - p) * (f - z) * side - (W.fee(p, a[3]) + W.fee(q, a[3])) * (f - z)


def trade(d: dict, g: np.ndarray, ev: list, st: dict, age: float, one_first: bool) -> tuple:
    """One recorded part for one account. Returns (counts, one-sided cost, $ bought, closed profit, trade rows)."""
    B, used, n, lost, usd, closed, T = d["books"], {}, collections.Counter(), 0.0, 0.0, 0.0, []
    st.setdefault("info", {})
    for j, buy, k, w, m, old in ev:
        pos = st["pos"].get(k)
        if old < age - 1e-9 or (st["cash"] < W.MIN_SHARES if buy else not pos):
            continue
        t, bw, bn, look = float(g[j]), B[w["condition_id"]], B[m["condition_id"]], W.ask if buy else W.bid
        (y, yq), (o, oq) = look(bw, True, t), look(bn, False, t)
        tag = (k, buy, round(y, 4), round(o, 4))
        if used.get(tag, 0) > t:
            continue
        unit = y + o + (1 if buy else -1) * (W.fee(y, w) + W.fee(o, m))
        x = math.floor(min(yq, oq, st["cash"] / unit if buy else pos[0]) + 1e-9)
        if x < W.MIN_SHARES or buy and x * min(y, o) < W.MIN_USD or not buy and unit <= pos[1] / pos[0]:
            continue
        used[tag] = t + W.REST
        n["attempts"] += 1
        r = (in_turn if one_first else together)((bw, True, y, w), (bn, False, o, m), buy, x, t, pos)
        if r is None:
            n["missed"] += 1
            continue
        lots, single, q, back = r
        about = [w["coin"], w["side"], w["level"], w["condition_id"], m["condition_id"]]
        n["one"] += bool(single) or any(z[2] for z in lots)
        if single:
            st["cash"] += back; closed += back; lost += back
            T.append([t, "undone " + ("buy" if buy else "sale"), *about, single, q, back])
        for x, unit, how in lots:
            r = 0.0
            if buy:
                pos = st["pos"].setdefault(k, [0.0, 0.0])
                pos[0], pos[1] = pos[0] + x, pos[1] + x * unit
                st["cash"] -= x * unit
                st["info"][k] = about[:3]
                usd += x * unit
            else:
                c = pos[1] * x / pos[0]
                pos[0], pos[1], r = pos[0] - x, pos[1] - c, x * unit - c
                st["cash"] += x * unit
                if pos[0] < 1e-9:
                    st["pos"].pop(k)
            closed += r
            n["buys" if buy else "sells"] += 1
            T.append([t, ("buy" if buy else "sell") + how, *about, x, unit, r])
    return n, lost, usd, closed, T


def play(d: dict, S: dict, res: dict) -> tuple | None:
    """One recorded part for all accounts: (ledger rows, trade rows). Updates S."""
    lo, hi = max(S["done_to"], d["span"][0] + 5), d["span"][1]
    if hi - lo < 60:
        return None
    (g, ev), led, tr = candidates(d, lo, res), [], []
    for m in d["ms"]:
        if m["condition_id"] in d["books"]:
            S["last"][m["condition_id"]] = K.top_at(d["books"][m["condition_id"]], hi)
    for name, prm in ACCOUNTS.items():
        st, row = S["acc"][name], []
        got = W.settle(st, res, lo, row)
        n, lost, usd, closed, T = trade(d, g, ev, st, **prm)
        led.append([name, d["key"], (hi - lo) / 3600, *(n[z] for z in ("attempts", "buys", "sells", "missed", "one")), lost, usd, got + closed, *W.worth(st, S["last"])])
        tr += [[name, d["key"], *x] for x in row + T]
    S["done_to"] = hi
    return led, tr


def load(d: Path) -> dict:
    f = d / "state.json"
    return json.loads(f.read_text()) if f.exists() else {"done_to": 0.0, "acc": {a: {"cash": W.BANK, "pos": {}} for a in ACCOUNTS}, "last": {}, "event": {}}


def held(S: dict) -> set:
    return {c for st in S["acc"].values() for k in st["pos"] for c in k.split("|")}


def save(d: Path, S: dict, led: list, tr: list) -> None:
    r4 = lambda x: [round(v, 4) if isinstance(v, float) else v for v in x]
    P.append(d / "ledger.csv", ",".join(LEDGER), [r4(x) for x in led])
    P.append(d / "trades.csv", ",".join(TRADES), [r4(x) for x in tr])
    (d / "state.json").write_text(json.dumps(S))
    report(d)


def run_hour(parts: list, out: Path, http) -> None:
    d = out / NAME
    d.mkdir(parents=True, exist_ok=True)
    S = load(d)
    S["event"] |= {m["condition_id"]: m["event_slug"] for p in parts for m in p["ms"]}
    res = K.results(http, {S["event"][c] for c in held(S) if c in S["event"]} | {m["event_slug"] for p in parts for m in p["ms"]})
    led, tr = [], []
    for p in parts:
        r = play(p, S, res)
        if r:
            led += r[0]
            tr += r[1]
            for x in r[0]:
                print(*x, flush=True)
    keep = held(S)
    S |= {"hour": parts[-1]["key"], "last": {c: v for c, v in S["last"].items() if c in keep and v[0] == v[0]}, "event": {c: v for c, v in S["event"].items() if c in keep}}
    save(d, S, led, tr)


def settle_only(out: Path, http, now: float) -> None:
    """Pays pairs that have settled, also after the recording has ended."""
    d = out / NAME
    if not (d / "state.json").exists():
        return
    S = load(d)
    if not held(S):
        return
    res, led, tr = K.results(http, {S["event"][c] for c in held(S) if c in S["event"]}), [], []
    for name, st in S["acc"].items():
        row = []
        got = W.settle(st, res, now, row)
        if row:
            led.append([name, S["hour"], 0.0, 0, 0, 0, 0, 0, 0.0, 0.0, got, *W.worth(st, S["last"])])
            tr += [[name, S["hour"], *x] for x in row]
    if led:
        save(d, S, led, tr)


def compare(l: pd.DataFrame, name: str) -> dict:
    """The three conditions of the rule for one account against L, on the hours so far."""
    e = l.groupby(["account", "hour"]).equity_sold.last().unstack(0).ffill()
    d = (e[name] - e["L"]).diff().fillna(e[name].iloc[0] - e["L"].iloc[0]).sort_values(ascending=False)
    x = l.groupby("account")[["attempts", "one_sided"]].sum()
    rate = x.one_sided / x.attempts.clip(lower=1)
    return dict(ahead=float(d.sum()), without=float(d.iloc[3:].sum()), rate=float(rate[name]), live=float(rate["L"]))


def report(d: Path) -> None:
    l = pd.read_csv(d / "ledger.csv", dtype={"hour": str})
    if not len(l):
        return
    L = ["# Twin markets: does waiting 1 second help? Three paper accounts of $500", "",
         f"No real orders. Hours {l.hour.min()} to {l.hour.max()} UTC, new hours only. Rules fixed on 2026-12-25 (paper_twins_wait.py). L is the comparison: the live rules, started at the same time.", "",
         "| | " + " | ".join(f"{a}: {TEXT[a]}" for a in ACCOUNTS) + " |", "|---|" + "---|" * len(ACCOUNTS)]
    z, s = l.groupby("account").last(), l.groupby("account")[["hours", "attempts", "buys", "sells", "missed", "one_sided", "one_sided_cost", "bought", "closed_profit"]].sum()
    drop = {a: (lambda e: (e.cummax() - e).max())(pd.concat([pd.Series([W.BANK]), l[l.account == a].equity_sold])) for a in ACCOUNTS}
    line = lambda t, f: L.append(f"| {t} | " + " | ".join(f(a) for a in ACCOUNTS) + " |")
    line("Hours", lambda a: f"{s.hours[a]:.1f}")
    line("Attempts / missed", lambda a: f"{s.attempts[a]:.0f} / {s.missed[a]:.0f}")
    line("Pairs bought / sold", lambda a: f"{s.buys[a]:.0f} / {s.sells[a]:.0f}")
    line("Only one side filled (cost $)", lambda a: f"{s.one_sided[a]:.0f} ({s.one_sided_cost[a]:+.2f})")
    line("Closed profit $", lambda a: f"{s.closed_profit[a]:+.2f}")
    line("**Profit if all is sold now $**", lambda a: f"**{z.equity_sold[a] - W.BANK:+.2f}**")
    line("Profit if open pairs wait for their $1", lambda a: f"{z.equity_at_end[a] - W.BANK:+.2f}")
    line("Open pairs, cost $", lambda a: f"{z.open_pairs[a]:.0f}, {z.open_cost[a]:.0f}")
    line("Worst drop (sold now) $", lambda a: f"{drop[a]:.2f}")
    L += ["", "| Rule, judged only at the end of the twins (31 December 2026) | A | B (for information) |", "|---|---|---|"]
    c = {a: compare(l, a) for a in ("A", "B")}
    L += ["| Ahead of L, sold now $ | " + " | ".join(f"{c[a]['ahead']:+.2f}" for a in c) + " |", "| The same without the best three hours $ | " + " | ".join(f"{c[a]['without']:+.2f}" for a in c) + " |",
          "| One-sided fills per attempt, against L | " + " | ".join(f"{c[a]['rate']:.0%} against {c[a]['live']:.0%}" for a in c) + " |"]
    (d / "SCORECARD.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["hourly"])
    ap.add_argument("--out", type=Path, default=P.ROOT)
    ap.add_argument("--start", default=START)
    ap.add_argument("--max", type=int, default=8)
    a = ap.parse_args()
    K.hourly(a.out.resolve(), a.start, a.max, NAME, run_hour)
    settle_only(a.out.resolve(), Http(), pd.Timestamp.now(tz="UTC").timestamp())


if __name__ == "__main__":
    main()
