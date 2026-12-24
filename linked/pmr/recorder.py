"""Live order books and trades to Parquet. Reads only: python -m pmr.recorder --minutes 2 --markets 20

Files: data/live/<day>/books_*.parquet, trades_*.parquet, gaps_*.parquet and health.jsonl. Every row has the exchange
time and our receive time. A gap row marks each stretch where the saved book cannot be trusted.
"""
import argparse
import asyncio
import json
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

URL = "wss://ws-subscriptions-clob.polymarket.com/ws/market"


class Feed:
    """Turns messages into rows and keeps a copy of each book to check the feed against itself. No network here."""

    def __init__(self):
        self.books, self.trades, self.gaps, self.unknown = [], [], [], Counter()
        self.live, self.last_ms, self.compared, self.mismatches = {}, {}, 0, 0
        self.min_delay_ms = None                           # far below zero = this computer's clock is slow
        self.waiting = {}                                  # token -> (last good moment, reason) after a lost connection

    def _gap(self, token, start, end, reason):
        self.gaps.append({"token": token, "from_ms": start, "to_ms": end, "reason": reason})

    def disconnected(self, now_ms, why):
        for token in self.live:
            self.waiting.setdefault(token, (self.last_ms.get(token, now_ms), f"disconnected: {why}"))
        self.live = {}

    def take(self, x, recv_ms):
        kind, ms = x.get("event_type"), int(x.get("timestamp") or 0)
        if kind == "book":
            t = x["asset_id"]
            book = {"BUY": {float(l["price"]): float(l["size"]) for l in x["bids"]}, "SELL": {float(l["price"]): float(l["size"]) for l in x["asks"]}}
            if t in self.waiting:
                start, why = self.waiting.pop(t)
                self._gap(t, start, recv_ms, why)
            self.live[t] = {"book": book, "epoch": x.get("epoch"), "seq": x.get("seq")}
            for side, levels in book.items():
                for p, s in levels.items():
                    self.books.append(self._row(ms, recv_ms, t, "snapshot", side, p, s, None, None, x.get("epoch"), x.get("seq")))
            self.last_ms[t] = recv_ms
        elif kind == "price_change":
            self.min_delay_ms = min(recv_ms - ms, recv_ms - ms if self.min_delay_ms is None else self.min_delay_ms)
            for c in x["price_changes"]:
                self._change(c, ms, recv_ms)
            for c in {c["asset_id"]: c for c in x["price_changes"]}.values():     # the best prices describe the finished message
                self._compare(c)
        elif kind == "last_trade_price":
            self.trades.append({"exchange_ms": ms, "recv_ms": recv_ms, "token": x["asset_id"], "price": float(x["price"]),
                                "size": float(x.get("size") or 0), "side": x["side"], "tx": x.get("transaction_hash")})
        elif kind != "tick_size_change":
            self.unknown[str(kind)] += 1

    def _change(self, c, ms, recv_ms):
        t, seq, epoch = c["asset_id"], c.get("seq"), c.get("epoch")
        bid, ask = (float(c[k]) if c.get(k) else None for k in ("best_bid", "best_ask"))
        self.books.append(self._row(ms, recv_ms, t, "change", c["side"], float(c["price"]), float(c["size"]), bid, ask, epoch, seq))
        live = self.live.get(t)
        if not live:
            self._gap(t, recv_ms, recv_ms, "change_before_snapshot")
            return
        if None not in (epoch, live["epoch"]) and epoch != live["epoch"]:
            self._gap(t, self.last_ms[t], recv_ms, "publisher_restart")
        elif None not in (seq, live["seq"]) and seq < live["seq"]:
            self._gap(t, self.last_ms[t], recv_ms, "sequence_backwards")
        live["epoch"], live["seq"], self.last_ms[t] = epoch, seq, recv_ms
        side = live["book"][c["side"]]
        side[float(c["price"])] = float(c["size"])
        if not float(c["size"]):
            del side[float(c["price"])]

    def _compare(self, c):
        live = self.live.get(c["asset_id"])
        if live and c.get("best_bid") and c.get("best_ask") and live["book"]["BUY"] and live["book"]["SELL"]:
            self.compared += 1
            self.mismatches += (abs(max(live["book"]["BUY"]) - float(c["best_bid"])) > 1e-9
                                or abs(min(live["book"]["SELL"]) - float(c["best_ask"])) > 1e-9)

    @staticmethod
    def _row(ms, recv, token, kind, side, price, size, bid, ask, epoch, seq):
        return {"exchange_ms": ms, "recv_ms": recv, "token": token, "kind": kind, "side": side, "price": price, "size": size,
                "best_bid": bid, "best_ask": ask, "epoch": epoch, "seq": seq}


class Store:
    def __init__(self, root):
        self.root, self.n = Path(root), 0

    def save(self, feed):
        now = datetime.now(timezone.utc)
        folder, self.n = self.root / f"{now:%Y%m%d}", self.n + 1
        folder.mkdir(parents=True, exist_ok=True)
        for name in ("books", "trades", "gaps"):
            rows = getattr(feed, name)
            if rows:
                pd.DataFrame(rows).to_parquet(folder / f"{name}_{now:%H%M%S%f}_{self.n:05d}.parquet", compression="zstd")
                rows.clear()

    def health(self, **what):
        self.root.mkdir(parents=True, exist_ok=True)
        with open(self.root / "health.jsonl", "a", encoding="utf8") as f:
            f.write(json.dumps({"utc": datetime.now(timezone.utc).isoformat(timespec="seconds")} | what) + "\n")


async def listen(tokens, feed, store, stop_at, save_every=60.0, silence=30.0, url=URL):
    import websockets
    wait, saved, count = 1.0, time.monotonic(), Counter()
    while time.time() < stop_at:
        try:
            async with websockets.connect(url, ping_interval=None, max_size=None, open_timeout=20) as ws:
                await ws.send(json.dumps({"assets_ids": tokens, "type": "market"}))
                pinged = heard = time.monotonic()
                count["connections"] += 1
                while time.time() < stop_at:
                    try:
                        raw = await asyncio.wait_for(ws.recv(), 5)
                        heard, wait = time.monotonic(), 1.0
                        if raw != "PONG":
                            data, now = json.loads(raw), time.time_ns() // 1_000_000
                            for x in data if isinstance(data, list) else [data]:
                                count["messages"] += 1
                                feed.take(x, now)
                    except asyncio.TimeoutError:
                        pass
                    t = time.monotonic()
                    if t - heard > silence:                # an open but dead line also loses data
                        raise ConnectionError("no answer")
                    if t - pinged > 10:
                        await ws.send("PING")
                        pinged = t
                    if t - saved > save_every:
                        store.health(**count, gaps=len(feed.gaps), compared=feed.compared, mismatches=feed.mismatches, unknown=dict(feed.unknown), min_delay_ms=feed.min_delay_ms)
                        store.save(feed)
                        saved = t
        except (OSError, websockets.WebSocketException, ConnectionError) as e:
            count["lost"] += 1
            feed.disconnected(time.time_ns() // 1_000_000, type(e).__name__)
            store.health(event="lost", error=str(e)[:200])
            await asyncio.sleep(wait)
            wait = min(wait * 2, 30)
    store.health(**count, gaps=len(feed.gaps), compared=feed.compared, mismatches=feed.mismatches, unknown=dict(feed.unknown), min_delay_ms=feed.min_delay_ms, event="end")
    store.save(feed)
    return count


def longshots(api, n):
    """Open Yes/No markets whose Yes is offered at 2-5 cents, busiest first."""
    from .collect import GAMMA
    out, offset = [], 0
    while len(out) < n and offset < 2000:
        page = api.get(f"{GAMMA}/markets", {"closed": "false", "limit": 100, "offset": offset, "order": "volume24hr", "ascending": "false"})
        out += [m for m in page if json.loads(m.get("outcomes") or "[]") == ["Yes", "No"] and .02 <= float(m.get("bestAsk") or 0) <= .05]
        offset += 100
    return out[:n]


if __name__ == "__main__":
    from .collect import Api
    p = argparse.ArgumentParser()
    p.add_argument("--minutes", type=float, default=2)
    p.add_argument("--markets", type=int, default=20)
    p.add_argument("--out", type=Path, default=Path(__file__).resolve().parents[1] / "data" / "live")
    a = p.parse_args()
    ms, feed = longshots(Api(), a.markets), Feed()
    toks = [t for m in ms for t in json.loads(m["clobTokenIds"])]
    print("markets", len(ms), "| messages", dict(asyncio.run(listen(toks, feed, Store(a.out), time.time() + a.minutes * 60))),
          "| compared", feed.compared, "mismatches", feed.mismatches, "unknown", dict(feed.unknown))
