"""NTP-corrected time and feed-outage accounting."""
from __future__ import annotations

import socket
import struct
import time

NTP_HOSTS = ("time.cloudflare.com", "time.google.com", "pool.ntp.org")
_EPOCH = 2208988800


def ntp_offset(t0: float, t1: float, t2: float, t3: float) -> float:
    """Seconds to add to the local clock: t0 sent, t1 server got, t2 server sent, t3 received."""
    return ((t1 - t0) + (t2 - t3)) / 2


def query_ntp(host: str, timeout: float = 3.0) -> tuple[float, float]:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.settimeout(timeout)
        t0 = time.time()
        s.sendto(b"\x1b" + 47 * b"\0", (host, 123))
        d = s.recv(48)
        t3 = time.time()

    def stamp(o):
        a, b = struct.unpack("!II", d[o:o + 8])
        return a - _EPOCH + b / 2**32
    return ntp_offset(t0, stamp(32), stamp(40), t3), t3 - t0


class Clock:
    """now() = local clock + last measured NTP offset. Offsets are logged so raw time is recoverable."""

    def __init__(self):
        self.offset, self.rtt, self.synced_at = 0.0, None, None

    def now(self) -> float:
        return time.time() + self.offset

    def sync(self) -> dict:
        got = {}
        for h in NTP_HOSTS:
            try:
                got[h] = query_ntp(h)
            except OSError:
                continue
        if got:
            host = min(got, key=lambda h: got[h][1])       # smallest round trip = smallest error
            self.offset, self.rtt = got[host]
            self.synced_at = time.time()
        return {"offset_s": round(self.offset, 4), "ok": bool(got),
                "all": {h: [round(o, 4), round(r, 4)] for h, (o, r) in got.items()}}


class Gaps:
    """Seconds during which no redundant feed was live."""

    def __init__(self, start: float):
        self.live: set[int] = set()
        self.dark_since: float | None = start
        self.total = 0.0

    def up(self, feed: int, t: float) -> None:
        if not self.live and self.dark_since is not None:
            self.total += max(0.0, t - self.dark_since)
            self.dark_since = None
        self.live.add(feed)

    def down(self, feed: int, t: float) -> None:
        if feed in self.live:
            self.live.discard(feed)
            if not self.live:
                self.dark_since = t

    def dark(self, now: float) -> float:
        return self.total + (max(0.0, now - self.dark_since) if self.dark_since is not None else 0.0)
