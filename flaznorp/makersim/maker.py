"""Resting orders at the best price, replayed on recorded books. Pure Python, no dependencies.

Conservative choices: we join behind all size shown when the order arrives, cancellations ahead of us never help, and a
cancelled order can still be hit until the cancel arrives. `front=True` gives the other bound: always first in the queue.
"""
from __future__ import annotations

from bisect import bisect_right

BID, ASK = 0, 1
EPS = 1e-9


class Order:
    __slots__ = ("side", "price", "sent", "live", "dies", "ahead", "left", "spread", "mid", "move")

    def __init__(self, side, price, sent, live, left, spread, mid, move):
        self.side, self.price, self.sent, self.live, self.left = side, price, sent, live, left
        self.dies, self.ahead, self.spread, self.mid, self.move = float("inf"), None, spread, mid, move


def simulate(events, size: float, latency: float, start: float, end: float, front: bool = False, limit: float = 1e18) -> list[dict]:
    """events: (ts, kind, side, price, size, best_bid, best_ask) in order. kind 0 = level set to `size`, 1 = level of a
    snapshot, 2 = public trade where `side` is the taker's (0 buys, 1 sells). One order of `size` per side."""
    levels: tuple[dict, dict] = ({}, {})
    orders: list[Order] = []
    fills: list[dict] = []
    mt, mm = [], []                      # history of the mid price
    bb = ba = None
    pos = 0.0

    def fill(o: Order, q: float, ts: float, through: bool) -> None:
        nonlocal pos
        q = min(q, o.left)
        o.left -= q
        pos += q if o.side == BID else -q
        fills.append({"ts": ts, "side": o.side, "price": o.price, "size": q, "through": through, "spread": o.spread, "mid": o.mid,
                      "move": o.move, "ahead": o.ahead or 0.0, "age": ts - o.sent})

    def requote(ts: float) -> None:
        on = start <= ts < end and bb is not None and ba is not None and 0 < bb < ba < 1
        for side, touch in ((BID, bb), (ASK, ba)):
            mine = [o for o in orders if o.side == side and o.dies == float("inf")]
            room = min(size, limit - pos if side == BID else limit + pos)
            for o in mine:
                if not on or abs(o.price - touch) > EPS or room <= EPS or o.left <= EPS:
                    o.dies = ts + latency if o.left > EPS else ts
            if on and room > EPS and not any(o.dies == float("inf") for o in mine):
                i = bisect_right(mt, ts - 30)
                mid = (bb + ba) / 2
                orders.append(Order(side, touch, ts, ts + latency, room, ba - bb, mid, mid - mm[i - 1] if i else 0.0))

    for ts, kind, side, price, sz, b, a in events:
        for o in orders:                 # orders that reached the book since the last event take their place in the queue
            if o.ahead is None and o.live <= ts:
                o.ahead = 0.0 if front else levels[o.side].get(round(o.price, 4), 0.0)
        if any(o.dies <= ts or o.left <= EPS for o in orders):
            orders = [o for o in orders if o.dies > ts and o.left > EPS]
        if kind == 2:
            hit = BID if side == 1 else ASK
            for o in orders:
                if o.side != hit or o.live > ts:
                    continue
                gap = o.price - price if hit == BID else price - o.price
                if gap > EPS:                                   # traded beyond our price: we were filled first
                    fill(o, o.left, ts, True)
                elif gap > -EPS:
                    if sz > o.ahead:
                        fill(o, sz - o.ahead, ts, False)
                    o.ahead = max(0.0, o.ahead - sz)
            requote(ts)
            continue
        lv = levels[side]
        if sz > 0:
            lv[round(price, 4)] = sz
        else:
            lv.pop(round(price, 4), None)
        if b is not None and a is not None and b == b and a == a and (b != bb or a != ba):
            bb, ba = b, a
            mt.append(ts)
            mm.append((b + a) / 2)
        requote(ts)
    return fills
