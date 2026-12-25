"""Pure rules of the low-bid paper test (no network). Rule fixed 25 Dec 2026: rustbot/research/low_bids/RULE.md on the owner's PC.

One bid of 1c on Up and one on Down in every new BTC 5-minute window, about 24 hours before it opens, held through settlement.
Both bids are kept only if at most LIMIT shares wait ahead of us on each side when our order arrives."""
from __future__ import annotations

PRICE, SIZE, LIMIT = 0.01, 50.0, 100.0
EPS = 1e-6


def volumes(trades: list) -> list:
    """What traded against bids: [[at 1c, below 1c] for Up, the same for Down].
    A trade is (outcome 0 Up / 1 Down, is_buy, price, size) of the taker. A taker who buys Down at 99c hits the 1c bids on Up."""
    v = [[0.0, 0.0], [0.0, 0.0]]
    for o, buy, p, q in trades:
        side, x = (1 - o, 1 - p) if buy else (o, p)
        if abs(x - PRICE) < EPS:
            v[side][0] += q
        elif x < PRICE:
            v[side][1] += q
    return v


def fill(v: list, ahead: float, size: float = SIZE) -> float:
    """Shares we get: volume at our price after the queue ahead of us, plus volume below our price, never more than our order."""
    return min(max(v[0] - ahead, 0.0) + v[1], size)


def keep(up: float | None, down: float | None) -> bool:
    return up is not None and down is not None and max(up, down) <= LIMIT


def result(vol: list, ahead: tuple, up_won: bool, size: float = SIZE) -> dict:
    a, b = fill(vol[0], ahead[0], size), fill(vol[1], ahead[1], size)
    cost = PRICE * (a + b)
    return dict(up=a, down=b, cost=cost, pnl=(a if up_won else b) - cost)


class Queue:
    """Shares waiting at 1c on one side over time, from the book messages. `at(t)` is the size at server time t (seconds), None if unknown."""

    def __init__(self):
        self.h: list = []

    def add(self, t: float, size: float) -> None:
        if not self.h or t >= self.h[-1][0]:
            self.h.append((t, size))
        else:                                   # a late message: keep time order
            self.h.append((t, size))
            self.h.sort(key=lambda z: z[0])

    def at(self, t: float) -> float | None:
        last = None
        for x, q in self.h:
            if x > t:
                break
            last = q
        return last
