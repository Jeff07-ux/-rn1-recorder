"""Live recorder (read only: no account, no orders).

  python -m recorder.run [--minutes N] [--root DIR]     stops by itself, or when <root>/STOP exists
Files under <root>/<YYYYMMDD>/: HH_book*.parquet (see hub.py for `kind`), HH_{markets,sports,fills,kalshi,
kalshi_event,espn,health}.jsonl.gz. `rt` is the receive time on the NTP-corrected clock.
"""
from __future__ import annotations

import argparse
import asyncio
import os
import random
import shutil
import statistics
import time
from pathlib import Path

from common.config import load
from common.http import CLOB, GAMMA, Http

from . import feeds
from .clock import Clock
from .hub import Hub, matches_rest
from .universe import parse_events
from .writer import BookWriter, JsonlWriter, compact_hour


class Recorder:
    def __init__(self, cfg, root: Path):
        self.cfg, self.root, self.clock = cfg, root, Clock()
        self.books, self.out = BookWriter(root), JsonlWriter(root)
        self.hub = Hub(self.books)
        self.started = 0.0
        self.rows: dict[str, dict] = {}          # condition -> market row
        self.extra: dict[str, dict] = {}         # markets he trades that discovery does not return
        self.pending: set[str] = set()           # event slugs to look up
        self.asked: set[str] = set()
        self.seen_at: dict[str, float] = {}
        self.rest = {"ok": 0, "bad": 0, "skipped": 0}
        self.restarts: dict[str, int] = {}
        self.http: Http | None = None
        self.mf = None

    def log(self, k: str, d: dict) -> None:
        self.out.write("health", self.clock.now(), {"k": k, **d})

    def on_fill(self, f: dict) -> None:
        if f["condition_id"] not in self.rows and f["event_slug"] and f["event_slug"] not in self.asked:
            self.pending.add(f["event_slug"])

    async def keep(self, name: str, make) -> None:
        while True:
            t = time.monotonic()
            try:
                await make()
            except asyncio.CancelledError:
                raise
            except BaseException as e:  # noqa: BLE001  one source failing must not stop the rest
                self.restarts[name] = self.restarts.get(name, 0) + 1
                self.log("restart", {"task": name, "err": repr(getattr(e, "exceptions", e))[:400]})
            await asyncio.sleep(1 if time.monotonic() - t > 60 else 5)

    async def universe(self) -> None:
        r = self.cfg.recorder
        while True:
            now = self.clock.now()
            if self.pending:
                ask, self.pending = list(self.pending)[:20], set(list(self.pending)[20:])
                self.asked |= set(ask)
                evs = await self.http.get(GAMMA + "/events", [("slug", s) for s in ask])
                for m in parse_events(evs, now, 72, 96):
                    self.extra[m["condition_id"]] = m
            rows = {m["condition_id"]: m for m in await feeds.discover(self.http, r.tags, now, r.lookback_h, r.horizon_h)}
            for c, m in list(self.extra.items()):
                if now - m["game_start"] > 12 * 3600:
                    del self.extra[c]
                else:
                    rows.setdefault(c, m)
            for c, m in rows.items():
                old = self.rows.get(c)
                if old is None or {**old, "volume24h": 0} != {**m, "volume24h": 0}:
                    self.out.write("markets", now, m)
            self.rows = rows
            self.mf.set_markets({m["tokens"][0]: m["tokens"][1] for m in rows.values()})
            self.seen_at["universe"] = now
            for _ in range(int(r.refresh_s / 5)):
                await asyncio.sleep(5)
                if self.pending:
                    break

    async def check_rest(self) -> None:
        """Compare live books with REST snapshots. The REST book must equal some state seen during the request."""
        while True:
            await asyncio.sleep(self.cfg.recorder.rest_check_s)
            live = [t for t, b in self.hub.books.items() if b.synced and (b.bids or b.asks)]
            for tok in random.sample(live, min(3, len(live))):
                start, self.hub.taps[tok] = self.hub.books[tok].copy(), []
                try:
                    await asyncio.sleep(1.0)
                    rest = await self.http.get(CLOB + "/book", {"token_id": tok}, tries=1)
                    await asyncio.sleep(1.5)
                    b = self.hub.books.get(tok)
                    if b is None or not b.synced:
                        self.rest["skipped"] += 1
                    elif matches_rest(start, self.hub.taps[tok], rest):
                        self.rest["ok"] += 1
                    else:
                        self.rest["bad"] += 1
                        self.log("rest_mismatch", {"token": tok, "changes": len(self.hub.taps[tok]),
                                                   "diff": b.diff(rest)[:10]})
                finally:
                    self.hub.taps.pop(tok, None)

    async def flush(self) -> None:
        hour = int(self.clock.now() // 3600)
        while True:
            await asyncio.sleep(self.cfg.recorder.part_s)
            free = shutil.disk_usage(self.root).free / 1e9
            if (free < self.cfg.min_free_gb) != self.books.paused:
                self.books.paused = not self.books.paused
                self.log("disk", {"free_gb": round(free, 2), "books_paused": self.books.paused})
            await asyncio.to_thread(self.books.write_part, self.books.take())
            self.health(free)
            self.out.flush()
            h = int(self.clock.now() // 3600)
            if h != hour:
                self.hub.checkpoint(self.clock.now())
                t = time.gmtime(hour * 3600)
                await asyncio.to_thread(compact_hour, self.root / time.strftime("%Y%m%d", t), time.strftime("%H", t))
                hour = h

    def health(self, free: float) -> None:
        now = self.clock.now()
        lag, self.hub.lags = sorted(self.hub.lags), []
        up = max(now - self.started, 1e-9)
        dark = [s.gaps.dark(now) for s in self.mf.shards]
        st = {"k": "minute", "up_s": round(up), "markets": len(self.rows),
              "synced": sum(b.synced for b in self.hub.books.values()), "shards": len(dark),
              "dark_s": round(statistics.fmean(dark), 2) if dark else None,
              "missed_seq": self.hub.missed(), "stats": dict(self.hub.stats), "connects": self.mf.connects,
              "lag_ms": [round(1000 * lag[int(len(lag) * q)]) for q in (.5, .95, .99)] if lag else None,
              "rest": self.rest, "restarts": self.restarts, "rows": self.books.rows, "free_gb": round(free, 2),
              "age_s": {k: round(now - v, 1) for k, v in self.seen_at.items()}}
        self.out.write("health", now, st)
        print(time.strftime("%H:%M:%S", time.gmtime(now)), {k: v for k, v in st.items() if k not in ("k",)}, flush=True)

    async def clock_task(self) -> None:
        while True:
            self.log("clock", await asyncio.to_thread(self.clock.sync))
            await asyncio.sleep(120)

    async def main(self, minutes: float | None) -> None:
        self.log("clock", await asyncio.to_thread(self.clock.sync))
        self.started = self.clock.now()
        r = self.cfg.recorder
        self.mf = feeds.MarketFeeds(self.hub, self.clock, r.shard_tokens, r.feeds_per_shard, self.log)
        async with Http() as self.http:
            jobs = {
                "universe": self.universe, "flush": self.flush, "rest": self.check_rest, "clock": self.clock_task,
                "sports": lambda: feeds.sports(self.clock, self.out, self.seen_at),
                "fills": lambda: feeds.fills(self.http, self.clock, self.out, self.cfg.wallet, r.fills_poll_s,
                                             self.on_fill, self.seen_at),
                "kalshi": lambda: feeds.kalshi(self.http, self.clock, self.out, r.kalshi_poll_s, self.seen_at),
                "espn": lambda: feeds.espn(self.http, self.clock, self.out, r.espn_poll_s, self.seen_at),
            }
            tasks = [asyncio.create_task(self.keep(n, f)) for n, f in jobs.items()]
            stop, end = self.root / "STOP", time.monotonic() + (minutes or 1e9) * 60
            while time.monotonic() < end and not stop.exists():
                await asyncio.sleep(1)
            self.health(shutil.disk_usage(self.root).free / 1e9)     # before the sockets are closed on purpose
            self.log("stop", {"asked": True})
            for t in tasks + self.mf.tasks:
                t.cancel()
            await asyncio.gather(*tasks, *self.mf.tasks, return_exceptions=True)
            self.books.flush()
            self.out.flush()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float)
    ap.add_argument("--root", type=Path)
    a = ap.parse_args()
    cfg = load()
    root = a.root or cfg.data / "recorded"
    root.mkdir(parents=True, exist_ok=True)
    (root / "pid").write_text(str(os.getpid()))
    asyncio.run(Recorder(cfg, root).main(a.minutes))


if __name__ == "__main__":
    main()
