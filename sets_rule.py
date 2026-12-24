"""Range sets on Polymarket's daily Bitcoin and Ethereum markets: which bets belong together, fees and the fair price.

A set is one range bet ("between $A and $B") plus the "above" bets at its borders. Together they pay a fixed amount.
No internet access here. Outcome 0 is Yes, 1 is No. Design: rustbot/docs/superpowers/specs/2026-12-24-range-set-paper-test-design.md
"""
from __future__ import annotations

import bisect
import json
import math
import re
from datetime import datetime
from statistics import NormalDist, median

N = NormalDist()
COINS = {"bitcoin": "BTCUSDT", "ethereum": "ETHUSDT"}


def fee(p: float, rate: float = .01) -> float:
    return rate * p * (1 - p)


def when(s: str) -> float:
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def bounds(question: str) -> tuple | None:
    """(kind, low border, high border) of a question, or None when it is another kind of market."""
    q = question.lower()
    k = [float(x.replace(",", "")) for x in re.findall(r"\$(\d[\d,]*\.?\d*)", q)]
    if "above" in q and len(k) == 1:
        return "above", k[0], None
    if "between" in q and len(k) == 2 and k[0] < k[1]:
        return "range", k[0], k[1]
    if "less than" in q and len(k) == 1:
        return "range", None, k[0]
    if ("greater than" in q or "or higher" in q) and len(k) == 1:
        return "range", k[0], None
    return None


def parse(event: dict, coin: str, closed: bool = False) -> list:
    out = []
    for m in event.get("markets") or []:
        b, toks = bounds(m.get("question") or ""), json.loads(m.get("clobTokenIds") or "[]")
        if not b or len(toks) != 2 or (m.get("closed") and not closed):
            continue
        out.append(dict(id=m["conditionId"].lower(), toks=toks, coin=coin, kind=b[0], lo=b[1], hi=b[2], end=when(m["endDate"]), question=m["question"],
                        rate=float((m.get("feeSchedule") or {}).get("rate") or 0) if m.get("feesEnabled", True) else 0.))
    return out


def build(markets: list) -> list:
    """All sets of one or more days. legs = [(market id, outcome)], the range bet first; rates in the same order."""
    above = {(m["coin"], m["end"], m["lo"]): m for m in markets if m["kind"] == "above"}
    out = []
    for r in markets:
        if r["kind"] != "range":
            continue
        a, b = (above.get((r["coin"], r["end"], k)) if k is not None else None for k in (r["lo"], r["hi"]))
        if (r["lo"] is not None and not a) or (r["hi"] is not None and not b):
            continue
        for y in (0, 1):
            legs = [(r, y)] + ([(a, 1 - y)] if a else []) + ([(b, y)] if b else [])
            out.append(dict(key=f"{r['id']}:{y}", coin=r["coin"], end=r["end"], lo=r["lo"], hi=r["hi"], y=y, pay=1 if y == 0 or len(legs) == 2 else 2,
                            legs=[(m["id"], s) for m, s in legs], rates=[m["rate"] for m, _ in legs]))
    return out


def side(token: int, taker: str, price: float) -> tuple:
    """What a buyer got in a real trade: (outcome, price). Selling Yes at 30c is the same as buying No at 70c."""
    return (token, price) if taker == "BUY" else (1 - token, 1 - price)


class Vol:
    """Volatility per square root of an hour, implied by real trades in the "above" markets of one coin and day."""

    def __init__(self, points: list | None = None):
        self.p = [tuple(x) for x in points or []]

    def add(self, t: float, p_yes: float, K: float, S: float | None, end: float) -> None:
        if S is None or not .05 < p_yes < .95 or not 600 < end - t < 86400:
            return
        z = N.inv_cdf(p_yes)
        if abs(z) < .35:                                    # close to 50c the volatility cannot be read from the price
            return
        v = math.log(S / K) / z / math.sqrt((end - t) / 3600)
        if .0005 < v < .05:
            bisect.insort(self.p, (t, v))

    def at(self, t: float) -> float | None:
        j = bisect.bisect_right(self.p, (t, math.inf))
        i = min(bisect.bisect_left(self.p, (t - 1800, -math.inf)), max(0, j - 10))
        return median(v for _, v in self.p[i:j]) if j > i else None

    def trim(self, t: float) -> None:
        self.p = self.p[-10:] if self.p and self.p[-1][0] < t - 7200 else [x for n, x in enumerate(self.p) if x[0] >= t - 7200 or n >= len(self.p) - 10]


def fair(s: dict, S: float | None, v: float | None, t: float) -> list | None:
    """Fair price of each bet of a set, or None when it cannot be known."""
    h = (s["end"] - t) / 3600
    if S is None or v is None or h <= .01:
        return None
    A, B = (N.cdf(math.log(S / k) / (v * math.sqrt(h))) if k is not None else d for k, d in ((s["lo"], 1.), (s["hi"], 0.)))
    y, r = s["y"], A - B
    return [1 - r if y else r] + ([A if y else 1 - A] if s["lo"] is not None else []) + ([1 - B if y else B] if s["hi"] is not None else [])
