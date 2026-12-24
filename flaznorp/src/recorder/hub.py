"""Merges redundant market sockets into one sequenced stream and keeps live books."""
from __future__ import annotations

from collections import Counter

from .book import Book, Status

CHANGE, LEVEL, TRADE, SNAPSHOT, BROKEN = 0, 1, 2, 3, 4      # `kind` column of the book files


class Hub:
    """Only the first outcome's book is stored: the second is its mirror image and shares its seq."""

    def __init__(self, sink):
        self.sink = sink
        self.books: dict[str, Book] = {}
        self.mirror: dict[str, str] = {}
        self.stats = Counter()
        self.taps: dict[str, list] = {}               # token -> changes seen while a REST check is open
        self._seen: dict[tuple, Counter] = {}         # trade key -> copies received per feed
        self._seen_old: dict[tuple, Counter] = {}
        self.lags: list[float] = []

    def add_market(self, a: str, b: str) -> None:
        self.books.setdefault(a, Book())
        self.mirror[b] = a

    def drop_market(self, a: str, b: str) -> None:
        self.books.pop(a, None)
        self.mirror.pop(b, None)

    def missed(self) -> int:
        return sum(b.missed for b in self.books.values()) + self.stats["missed_dropped"]

    def on_message(self, m: dict, rt: float, feed: int) -> set[str]:
        """Apply one message; returns the tokens whose book must be rebuilt from a snapshot."""
        kind, ts = m.get("event_type"), int(m.get("timestamp") or 0)
        resync: set[str] = set()
        if kind == "price_change":
            self.lags.append(rt - ts / 1000)
            for c in m["price_changes"]:
                tok = c["asset_id"]
                b = self.books.get(tok)
                if b is None:
                    continue
                st = b.change(c)
                self.stats[st.name.lower()] += 1
                if st is Status.APPLIED:
                    self.sink.level(rt, ts, tok, CHANGE, 0 if c["side"] == "BUY" else 1,
                                    float(c["price"]), float(c["size"]), b.seq or 0)
                    if tok in self.taps:
                        self.taps[tok].append(c)
                elif st is Status.GAP:
                    self.sink.level(rt, ts, tok, BROKEN, 0, 0.0, 0.0, b.seq or 0)
                    resync.add(tok)
        elif kind == "book":
            tok = m["asset_id"]
            b = self.books.get(tok)
            if b is not None:
                st = b.snapshot(m)
                self.stats["snap_" + st.name.lower()] += 1
                if st is Status.APPLIED:
                    self._store(b, tok, rt, ts)
                    if tok in self.taps:
                        self.taps[tok].append(m)
        elif kind == "last_trade_price":
            key = (m["asset_id"], m["timestamp"], m["price"], m["size"], m["side"], m.get("transaction_hash"))
            c = self._seen.get(key)
            if c is None:
                c = self._seen_old.get(key) or Counter()
                self._seen[key] = c
                if len(self._seen) > 50_000:
                    self._seen_old, self._seen = self._seen, {key: c}
            before = max(c.values(), default=0)
            c[feed] += 1
            if c[feed] > before:
                self.stats["trade"] += 1
                self.sink.trade(rt, ts, m["asset_id"], 0 if m["side"] == "BUY" else 1,
                                float(m["price"]), float(m["size"]))
        else:
            self.stats["other_" + str(kind)] += 1
        return resync

    def _store(self, b: Book, tok: str, rt: float, ts: int) -> None:
        seq = b.seq or 0
        self.sink.level(rt, ts, tok, SNAPSHOT, 0, 0.0, 0.0, seq)
        for side, levels in ((0, b.bids), (1, b.asks)):
            for p, s in levels.items():
                self.sink.level(rt, ts, tok, LEVEL, side, p, s, seq)

    def checkpoint(self, rt: float) -> None:
        """Write every live book in full, so each hour's file can be replayed on its own."""
        for tok, b in self.books.items():
            if b.synced:
                self._store(b, tok, rt, 0)

    def mark_broken(self, tokens, rt: float) -> None:
        """All sockets for these tokens are down: their books are unreliable until the next snapshot."""
        for tok in tokens:
            b = self.books.get(tok)
            if b is not None and b.synced:
                b.synced = False
                self.sink.level(rt, 0, tok, BROKEN, 0, 0.0, 0.0, b.seq or 0)


def matches_rest(start: Book, changes: list, rest: dict) -> bool:
    """True if `rest` equals the book at `start` or after any prefix of the changes that followed."""
    b = start.copy()
    if not b.diff(rest):
        return True
    for c in changes:
        b.snapshot(c) if "bids" in c else b.change(c)
        if not b.diff(rest):
            return True
    return False
