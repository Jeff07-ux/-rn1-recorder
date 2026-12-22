"""Paper test of the twin-market pairs of wallet 0xcac5 (2026-12-22, approved by the user). Paper only: no real orders, no secrets.

Twins: two Bitcoin / Ethereum / Solana (recorded since the evening of 2026-12-22) price-level markets on the same level and side that end at the same time, both already running and still open, such as
"dip to $40,000 in December" and "... by December 31, 2026". From now on both can only end the same way, so Yes in one plus No in the other pays $1.
Buy both when they cost at most BUY after fees, sell both when they bring at least SELL after fees (and more than they cost), otherwise wait for the $1.
Every decision takes LAG seconds. Each side is its own order at the price that was seen: when only one side fills, the other is tried
again LAG later (pair at most FIX after fees; for a sale at least its cost), and what is still single is undone at that moment's price.
Size: what is shown at that price, on both sides; the same offer counts once per REST seconds. Rules fixed before the forward test, which starts at START;
a first replay on this PC covered 2026-12-22 03:51 to 10:59 UTC. Usage: python paper_twins.py hourly | run (local parts in --out DIR/prep)"""
import argparse, json, math, pickle
from pathlib import Path

import numpy as np
import pandas as pd

import paper_levels as P
import paper_maker as K
from rn1bot.http import Http

NAME, START = "paper_twins", "2026122215"
BANK, BUY, SELL, FIX, LAG, REST, STEP = 500.0, .994, .997, .998, .8, 30.0, .25
MIN_SHARES, MIN_USD, STOP = 5.0, 1.0, 600.0               # smallest order; no purchases in the last 10 minutes of a market
WINDOW = {"day": 86400, "week": 604800}                   # month and year markets are running since before the recording
LEDGER = "hour hours buys sells missed one_sided one_sided_cost bought closed_profit open_pairs open_cost cash equity_sold equity_at_end".split()
TRADES = "hour t what coin side level wide narrow shares price profit".split()


def twins(ms: list, now: float) -> list:
    """(wide, narrow) in both orders for every pair of markets that must end the same way from `now` on."""
    g, out = {}, []
    for m in ms:
        if m["end_ts"] > now >= m["end_ts"] - WINDOW.get(m["kind"], math.inf):
            g.setdefault((m["coin"], m["side"], float(m["level"])), []).append(m)
    for x in g.values():
        out += [(a, b) for a in x for b in x if a is not b and abs(a["end_ts"] - b["end_ts"]) <= 60]
    return out


def fee(p, m: dict):
    return ((m.get("fee_schedule") or {}).get("rate") or 0.0) * p * (1 - p)


def depth(book: dict, side: int, price: float, t: float) -> float:
    """Shares shown at a price of the Yes book (side 0 bids, 1 asks)."""
    x = book["lv"].get((side, round(float(price), 4)))
    i = -1 if x is None or t < book["known"] else np.searchsorted(x[0], t, side="right") - 1
    return float(x[1][i]) if i >= 0 else 0.0


def ask(book: dict, yes: bool, t: float) -> tuple:
    """(price, shares) to buy Yes, or to buy No, at once."""
    b, a = K.top_at(book, t)
    return (a, depth(book, 1, a, t)) if yes else (1 - b, depth(book, 0, b, t))


def bid(book: dict, yes: bool, t: float) -> tuple:
    b, a = K.top_at(book, t)
    return (b, depth(book, 0, b, t)) if yes else (1 - a, depth(book, 1, a, t))


def settle(st: dict, res: dict, now: float, row: list) -> float:
    """Pays the pairs whose two markets are both settled. Returns the profit."""
    got = 0.0
    for k in [k for k in st["pos"] if all(c in res and res[c][1] <= now for c in k.split("|"))]:
        w, n = k.split("|")
        x, cost = st["pos"].pop(k)[:2]
        pay = x * (res[w][0] + 1 - res[n][0])
        st["cash"] += pay
        got += pay - cost
        row.append([now, "settled", *st["info"].get(k, ["", "", 0]), w, n, x, pay / x, pay - cost])
    return got


def play(d: dict, st: dict, res: dict, last: dict, done_to: float) -> tuple | None:
    """One recorded part: (ledger row, trade rows, end of the part). Updates st and last (bid, ask of Yes per market)."""
    lo, hi = max(done_to, d["span"][0] + 5), d["span"][1]
    if hi - lo < 60:
        return None
    B, T, n, used = d["books"], [], dict(buys=0, sells=0, missed=0, one=0, usd=0.0, lost=0.0), {}
    st.setdefault("info", {})
    closed = settle(st, res, lo, T)
    g = np.arange(math.ceil(lo), hi - 2 * LAG - .1, STEP)
    ev = []
    for w, m in twins([m for m in d["ms"] if m["condition_id"] in B], lo):
        k, bw, bn = f"{w['condition_id']}|{m['condition_id']}", B[w["condition_id"]], B[m["condition_id"]]
        (yb, ya), (nb, na) = ((np.where(i >= 0, b["bb"][i], np.nan), np.where(i >= 0, b["ba"][i], np.nan)) for b in (bw, bn) for i in [np.searchsorted(b["bt"], g, side="right") - 1])
        end = min([w["end_ts"], *(res[c][1] for c in k.split("|") if c in res)])
        ok = (yb > 0) & (ya < 1) & (nb > 0) & (na < 1) & (g < end)
        cost, back = ya + 1 - nb + fee(ya, w) + fee(nb, m), yb + 1 - na - fee(yb, w) - fee(na, m)
        ev += [(j, 1, k, w, m) for j in np.flatnonzero(ok & (g < end - STOP) & (cost <= BUY + 1e-9))]
        ev += [(j, 0, k, w, m) for j in np.flatnonzero(ok & (back >= SELL - 1e-9))]
    for j, buy, k, w, m in sorted(ev, key=lambda z: z[:3]):
        t, bw, bn, pos = float(g[j]), B[w["condition_id"]], B[m["condition_id"]], st["pos"].get(k)
        look = ask if buy else bid
        if not buy and not pos or buy and st["cash"] < MIN_SHARES:
            continue
        (y, yq), (o, oq) = look(bw, True, t), look(bn, False, t)
        tag = (k, buy, round(y, 4), round(o, 4))
        if used.get(tag, 0) > t:
            continue
        unit = y + o + (1 if buy else -1) * (fee(y, w) + fee(o, m))
        x = math.floor(min(yq, oq, st["cash"] / unit if buy else pos[0]) + 1e-9)
        if x < MIN_SHARES or buy and x * min(y, o) < MIN_USD or not buy and unit <= pos[1] / pos[0]:
            continue
        used[tag] = t + REST
        got, side = [], 1 if buy else -1
        for b, yes, lim in ((bw, True, y), (bn, False, o)):       # each order on its own, at the price that was seen or better
            p, q = look(b, yes, t + LAG)
            got.append((p, min(x, math.floor(q))) if (lim - p) * side >= -1e-9 else (lim, 0))
        (y, a), (o, c) = got
        x = min(a, c)
        extra, (mk, bk, yes, p) = max(a, c) - x, (w, bw, True, y) if a > c else (m, bn, False, o)
        if not max(a, c):
            n["missed"] += 1
            continue
        about, lots = [w["coin"], w["side"], w["level"]], [(x, y + o + side * (fee(y, w) + fee(o, m)), "")] if x else []
        if extra:                                                  # only one side filled
            n["one"] += 1
            mo, bo, other = (m, bn, False) if yes else (w, bw, True)
            q, shown = look(bo, other, t + 2 * LAG)                # first choice: the missing side at its price LAG later
            unit, z = p + q + side * (fee(p, mk) + fee(q, mo)), min(extra, math.floor(shown))
            if z > 0 and (unit <= FIX + 1e-9 if buy else unit >= pos[1] / pos[0]):
                lots.append((z, unit, " (second try)"))
                extra -= z
        if extra:                                                  # otherwise undo the rest of the filled side
            q = (bid if buy else ask)(bk, yes, t + 2 * LAG)[0]
            q = q if q == q else p - side * .01
            r = (q - p) * extra * side - (fee(p, mk) + fee(q, mk)) * extra
            st["cash"] += r
            closed += r
            n["lost"] += r
            T.append([t, "undone " + ("buy" if buy else "sale"), *about, w["condition_id"], m["condition_id"], extra, q, r])
        for x, unit, how in lots:
            st["cash"] -= side * x * unit
            if buy:
                pos = st["pos"].setdefault(k, [0.0, 0.0])
                pos[0], pos[1], r = pos[0] + x, pos[1] + x * unit, 0.0
                st["info"][k] = about
                n["usd"] += x * unit
            else:
                c = pos[1] * x / pos[0]
                pos[0], pos[1], r = pos[0] - x, pos[1] - c, x * unit - c
                if pos[0] < 1e-9:
                    st["pos"].pop(k)
            closed += r
            n["buys" if buy else "sells"] += 1
            T.append([t, ("buy" if buy else "sell") + how, *about, w["condition_id"], m["condition_id"], x, unit, r])
    for m in d["ms"]:
        if m["condition_id"] in B:
            last[m["condition_id"]] = K.top_at(B[m["condition_id"]], hi)
    T = [[d["key"], *r] for r in T]
    return [d["key"], (hi - lo) / 3600, n["buys"], n["sells"], n["missed"], n["one"], n["lost"], n["usd"], closed, *worth(st, last)], T, hi


def worth(st: dict, last: dict) -> list:
    """open pairs, their cost, cash, worth if sold now, worth when every pair has paid its $1."""
    x, c = sum(p[0] for p in st["pos"].values()), sum(p[1] for p in st["pos"].values())
    sold = 0.0
    for k, p in st["pos"].items():
        (b, _), (_, a) = (last.get(z, (math.nan, math.nan)) for z in k.split("|"))
        sold += p[1] if b != b or a != a else p[0] * (b + 1 - a - .01 * (b * (1 - b) + a * (1 - a)))
    return [x, c, st["cash"], st["cash"] + sold, st["cash"] + x]


def save(d: Path, S: dict, led: list, tr: list) -> None:
    r4 = lambda x: [round(v, 4) if isinstance(v, float) else v for v in x]
    P.append(d / "ledger.csv", ",".join(LEDGER), [r4(x) for x in led])
    P.append(d / "trades.csv", ",".join(TRADES), [r4(x) for x in tr])
    (d / "state.json").write_text(json.dumps(S))
    report(d)


def run_hour(parts: list, out: Path, http) -> None:
    d = out / NAME
    d.mkdir(parents=True, exist_ok=True)
    S = json.loads((d / "state.json").read_text()) if (d / "state.json").exists() else {"done_to": 0.0, "st": {"cash": BANK, "pos": {}}, "last": {}, "event": {}}
    S["event"] |= {m["condition_id"]: m["event_slug"] for p in parts for m in p["ms"]}
    held = {c for k in S["st"]["pos"] for c in k.split("|")}
    res = K.results(http, {S["event"][c] for c in held if c in S["event"]} | {m["event_slug"] for p in parts for m in p["ms"]})
    last, led, tr = {c: tuple(v) for c, v in S["last"].items()}, [], []
    for p in parts:
        r = play(p, S["st"], res, last, S["done_to"])
        if r:
            led.append(r[0])
            tr += r[1]
            S["done_to"] = r[2]
            print(*r[0], flush=True)
    keep = {c for k in S["st"]["pos"] for c in k.split("|")}
    S |= {"hour": parts[-1]["key"], "last": {c: v for c, v in last.items() if c in keep and v[0] == v[0]}, "event": {c: v for c, v in S["event"].items() if c in keep}}
    save(d, S, led, tr)


def settle_only(out: Path, http, now: float) -> None:
    """Pays pairs that have settled, also after the recording has ended."""
    d = out / NAME
    if not (d / "state.json").exists():
        return
    S, T = json.loads((d / "state.json").read_text()), []
    held = {c for k in S["st"]["pos"] for c in k.split("|")}
    if not held:
        return
    got = settle(S["st"], K.results(http, {S["event"][c] for c in held if c in S["event"]}), now, T)
    if T:
        save(d, S, [[S["hour"], 0.0, 0, 0, 0, 0, 0.0, 0.0, got, *worth(S["st"], S["last"])]], [[S["hour"], *r] for r in T])


def report(d: Path) -> None:
    l, t = (pd.read_csv(d / x, dtype={"hour": str}) for x in ("ledger.csv", "trades.csv"))
    if not len(l):
        return
    e, z = pd.concat([pd.Series([BANK]), l.equity_sold]), l.iloc[-1]
    L = [f"# Twin markets, one paper account of ${BANK:g}", "", f"No real orders. Hours {l.hour.min()} to {l.hour.max()} UTC. Rules fixed on 2026-12-22 (paper_twins.py): buy Yes + No in two markets that must end "
         f"the same way for at most ${BUY} after fees, sell both for at least ${SELL}, otherwise wait for $1.", "", "| | |", "|---|---|",
         f"| Hours | {l.hours.sum():.1f} |", f"| Pairs bought / sold / missed | {l.buys.sum()} / {l.sells.sum()} / {l.missed.sum()} |", f"| Only one side filled (cost $) | {l.one_sided.sum()} ({l.one_sided_cost.sum():+.2f}) |",
         f"| Bought $ | {l.bought.sum():,.0f} |", f"| **Closed profit $** | **{l.closed_profit.sum():+.2f}** |", f"| Profit if all is sold now $ | {z.equity_sold - BANK:+.2f} |",
         f"| Profit if open pairs wait for their $1 | {z.equity_at_end - BANK:+.2f} |", f"| Open pairs, cost $ | {z.open_pairs:.0f}, {z.open_cost:.0f} |", f"| Worst drop (sold now) $ | {(e.cummax() - e).max():.2f} |"]
    if len(t):
        day = l.groupby(l.hour.str[:8]).agg(buys=("buys", "sum"), sells=("sells", "sum"), profit=("closed_profit", "sum"))
        L += ["", "| Day | Buys | Sells | Closed profit $ |", "|---|---|---|---|", *(f"| {k} | {r.buys:.0f} | {r.sells:.0f} | {r.profit:+.2f} |" for k, r in day.iterrows())]
    (d / "SCORECARD.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["hourly", "run"])
    ap.add_argument("--out", type=Path, default=P.ROOT)
    ap.add_argument("--start", default=START)
    ap.add_argument("--max", type=int, default=8)
    a = ap.parse_args()
    if a.what == "hourly":
        K.hourly(a.out.resolve(), a.start, a.max, NAME, run_hour)
        return settle_only(a.out.resolve(), Http(), pd.Timestamp.now(tz="UTC").timestamp())
    st, last, done, res = {"cash": BANK, "pos": {}}, {}, 0.0, pickle.loads((a.out / "results.pkl").read_bytes())
    for f in sorted((a.out / "prep").glob("*.pkl")):
        r = play(pickle.loads(f.read_bytes()), st, res, last, done)
        if r:
            done = r[2]
            print(*(round(v, 3) if isinstance(v, float) else v for v in r[0]), flush=True)
            for x in r[1]:
                print("    ", pd.Timestamp(x[1], unit="s").strftime("%H:%M:%S"), x[2], x[3], x[5], x[8], round(x[9], 4), round(x[10], 3))


if __name__ == "__main__":
    main()
