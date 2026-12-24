"""Turns the files of paper_cheap.py into SCORECARD.md. Usage: python cheap_report.py paper_cheap"""
import csv, json, sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from cheap_accounts import ACCOUNTS, DAY, START

BANDS = [.08, .2, .4, .6, .8, .92]
cell = lambda side, price: side * 7 + int(np.digitize(price, BANDS))


def rows(d, name):
    f = d / f"{name}.jsonl"
    out = []
    for x in f.read_text(encoding="utf-8").splitlines() if f.exists() else []:
        try:
            out.append(json.loads(x))
        except ValueError:
            pass                                                             # last line of a stopped run
    return out


def finished(log):
    """One row per bet that is completely sold or paid out: result per share in cents, after fees."""
    B = {x["bet"]: dict(x, pl=0.0, out=0.0, last=0) for x in log if x["event"] == "buy"}
    for x in log:
        if x["event"] != "buy" and x["bet"] in B:
            b = B[x["bet"]]
            b["pl"], b["out"], b["last"] = b["pl"] + x["pl"], b["out"] + x["shares"], x["t"]
    return [dict(b, c=100 * b["pl"] / b["shares"], day=int(b["t"] // DAY), cell=cell(b["side"], b["price"])) for b in B.values() if b["out"] >= b["shares"] * (1 - 1e-6)]


def spread(v, seed=1, n=2000):
    """95% range of a mean, redrawn by day; v: [(day, value)]."""
    days = sorted({d for d, _ in v})
    if len(days) < 5:
        return None
    i = {d: k for k, d in enumerate(days)}
    s, m = np.zeros(len(days)), np.zeros(len(days))
    for d, x in v:
        s[i[d]] += x; m[i[d]] += 1
    w = np.random.default_rng(seed).multinomial(len(days), np.ones(len(days)) / len(days), n)
    return tuple(np.quantile((w @ s) / (w @ m), [.025, .975]))


def against_random(bets, rnd, seed=1, n=2000):
    """(mean gain over random buys of the same side and price band, 95% range, bets used). Days are redrawn for both together."""
    have = {r["cell"] for r in rnd}
    bets = [b for b in bets if b["cell"] in have]
    if not bets:
        return None, None, 0
    days = sorted({x["day"] for x in [*bets, *rnd]})
    i = {d: k for k, d in enumerate(days)}
    S = np.zeros((4, len(days), 14))
    for k, src in ((0, bets), (2, rnd)):
        for x in src:
            S[k, i[x["day"]], x["cell"]] += x["c"]; S[k + 1, i[x["day"]], x["cell"]] += 1

    def diff(w):
        bs, bn, rs, rn = (w @ S[k] for k in range(4))
        ok = rn > 0
        return np.where(ok, bs - bn * rs / np.where(ok, rn, 1), 0).sum(-1) / np.maximum(np.where(ok, bn, 0).sum(-1), 1e-9)

    mean = float(diff(np.ones(len(days))))
    if len({b["day"] for b in bets}) < 5:
        return mean, None, len(bets)
    w = np.random.default_rng(seed).multinomial(len(days), np.ones(len(days)) / len(days), n)
    w = w[(w @ S[1].sum(1)) > 0]
    return mean, tuple(np.quantile(diff(w), [.025, .975])), len(bets)


def same_buys(a, b):
    """[(day, gain of a minus gain of b)] for bets both accounts bought in the same moment."""
    k = {(x["cid"], x["side"], x["t"]): x for x in b}
    return [(x["day"], x["c"] - k[x["cid"], x["side"], x["t"]]["c"]) for x in a if (x["cid"], x["side"], x["t"]) in k]


def fall(values):
    v = np.array([START, *values])
    top = np.maximum.accumulate(v)
    return 100 * float(((v - top) / top).min())


rng = lambda r: f"{r[0]:+.1f} to {r[1]:+.1f}" if r else "too few days"
num = lambda x, f="{:+.1f}": f.format(x) if x is not None else "none yet"


def scorecard(d):
    st = json.loads((d / "state.json").read_text(encoding="utf-8")) if (d / "state.json").exists() else None
    T, X, checks, sig = rows(d, "trades"), rows(d, "random"), rows(d, "checks"), rows(d, "signals")
    done, rnd = finished(T), finished(X)
    bal = list(csv.DictReader(open(d / "balance.csv", encoding="utf-8"))) if (d / "balance.csv").exists() else []
    L = ["# Cheap-level paper test", "", "Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.", ""]
    if st:
        total = st["last_minute"] - int(st["start"] // 60) + 1 if st["last_minute"] else 0
        L += [f"Started {datetime.fromtimestamp(st['start'], timezone.utc):%d %B %Y %H:%M} UTC. Last read: {bal[-1]['time'] if bal else 'none'}. "
              f"Minutes without a good read: {max(total - st['minutes'], 0)} of {total}. Signals: {len(sig)}.", ""]
    L += ["| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |", "|---|---|---|---|---|---|---|---|---|---|"]
    for n, r in ACCOUNTS.items():
        b = [x for x in bal if x["account"] == n]
        f = [x for x in done if x["account"] == n]
        m, q, _ = against_random(f, [x for x in rnd if x["exit"] == r["exit"]])
        L.append(f"| {n} | {'$' + b[-1]['at_middle_price'] if b else '$1000'} | {'$' + b[-1]['if_sold_now'] if b else '$1000'} | {fall([float(x['at_middle_price']) for x in b]):.0f}% | "
                 f"{sum(t['event'] == 'buy' and t['account'] == n for t in T)} | {len(f)} | {num(float(np.mean([x['c'] for x in f])) if f else None)} | "
                 f"{rng(spread([(x['day'], x['c']) for x in f]))} | {num(m)} | {rng(q)} |")
    L += ["", "## Questions", ""]
    ctl, mn = ([x for x in done if x["account"] == a] for a in ("Control", "Main"))
    p = same_buys(mn, ctl)
    L.append(f"- Smart exit against 24 hours, same buys ({len(p)}): {num(float(np.mean([x for _, x in p])) if p else None)} cents a share, 95% range {rng(spread(p))}.")
    ex = [x for x in done if x["account"] == "Experiment" and x["kind"] == "extra"]
    m, q, k = against_random(ex, [x for x in rnd if x["exit"] == "smart"])
    L.append(f"- Extra signal alone against random buys ({k}): {num(m)} cents a share, 95% range {rng(q)}.")
    L.append(f"- Random buys finished: {len(rnd) // 2} pairs; 24 hours {num(mean(rnd, '24h'))}, smart exit {num(mean(rnd, 'smart'))} cents a share.")
    L += ["", "## Prices we got", "", "Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.", "",
          "| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |", "|---|---|---|---|---|---|"]
    for w, s in (("buy", 1), ("sell", -1)):
        c = [x for x in checks if x["what"] == w]
        side = lambda x, y: y if x["side"] == 0 else 1 - y
        a = [100 * s * (x["price"] - side(x, x["mid0"])) for x in c if x["mid0"] is not None]
        e = [100 * s * (x["price"] - x["real"]) for x in c if x.get("real") is not None]
        g = [100 * (side(x, x["mid60"]) - side(x, x["mid0"])) for x in c if x["mid60"] is not None and x["mid0"] is not None]
        L.append(f"| {w} | {len(c)} | {num(float(np.mean(a)) if a else None)} | {len(e)} | {num(float(np.mean(e)) if e else None)} | {num(float(np.mean(g)) if g else None)} |")
    r = [t["reaction"] for t in T if t["event"] == "buy"]
    L += ["", f"Seconds from reading the books to the paper buy: {num(float(np.median(r)) if r else None, '{:.1f}')} (middle value).", "",
          "## Decisions, fixed before the start", "", "- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.",
          "- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.", ""]
    return "\n".join(L)


def mean(rnd, ex):
    v = [x["c"] for x in rnd if x["exit"] == ex]
    return float(np.mean(v)) if v else None


if __name__ == "__main__":
    d = Path(sys.argv[1])
    d.mkdir(parents=True, exist_ok=True)
    (d / "SCORECARD.md").write_text(scorecard(d), encoding="utf-8")
