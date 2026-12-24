"""One outcome's order book, kept in sync by the exchange's epoch / seq numbers."""
from __future__ import annotations

from enum import Enum


class Status(Enum):
    APPLIED = 0
    DUPLICATE = 1         # already seen (the second socket, or an old snapshot)
    GAP = 2               # numbers were skipped or the publisher restarted: rebuild
    NEED_SNAPSHOT = 3     # waiting for a snapshot; the change was not applied


def _levels(rows) -> dict[float, float]:
    return {float(r["price"]): float(r["size"]) for r in rows or () if float(r["size"]) > 0}


class Book:
    __slots__ = ("bids", "asks", "epoch", "seq", "synced", "missed")

    def __init__(self):
        self.bids: dict[float, float] = {}
        self.asks: dict[float, float] = {}
        self.epoch = self.seq = None
        self.synced = False
        self.missed = 0            # sequence numbers never received

    def snapshot(self, m: dict) -> Status:
        epoch, seq = m.get("epoch"), m.get("seq")
        if self.synced and seq is not None and epoch == self.epoch and self.seq is not None and seq <= self.seq:
            return Status.DUPLICATE
        self.bids, self.asks = _levels(m.get("bids")), _levels(m.get("asks"))
        self.epoch, self.seq, self.synced = epoch, seq, True
        return Status.APPLIED

    def change(self, c: dict) -> Status:
        if not self.synced:
            return Status.NEED_SNAPSHOT
        epoch, seq = c.get("epoch"), c.get("seq")
        if seq is not None and self.seq is not None:
            if epoch != self.epoch:
                self.synced = False
                return Status.GAP
            if seq <= self.seq:
                return Status.DUPLICATE
            if seq > self.seq + 1:
                self.missed += seq - self.seq - 1
                self.synced = False
                return Status.GAP
        elif seq is None and self.seq is not None:
            self.synced = False
            return Status.GAP
        side = self.bids if c["side"] == "BUY" else self.asks
        price, size = float(c["price"]), float(c["size"])
        if size > 0:
            side[price] = size
        else:
            side.pop(price, None)
        if seq is not None:
            self.epoch, self.seq = epoch, seq
        return Status.APPLIED

    def best(self) -> tuple[float | None, float | None]:
        return max(self.bids, default=None), min(self.asks, default=None)

    def copy(self) -> "Book":
        b = Book()
        b.bids, b.asks = dict(self.bids), dict(self.asks)
        b.epoch, b.seq, b.synced, b.missed = self.epoch, self.seq, self.synced, self.missed
        return b

    def diff(self, m: dict) -> list[tuple[str, float, float, float]]:
        """Levels where this book and a REST or stream snapshot disagree: (side, price, ours, theirs)."""
        out = []
        for name, ours, theirs in (("bid", self.bids, _levels(m.get("bids"))),
                                   ("ask", self.asks, _levels(m.get("asks")))):
            for p in sorted(ours.keys() | theirs.keys()):
                a, b = ours.get(p, 0.0), theirs.get(p, 0.0)
                if abs(a - b) > 1e-6:
                    out.append((name, p, a, b))
        return out
