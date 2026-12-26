"""Read-only recorder of Polymarket crypto Up/Down markets (5m, 15m). Places no orders. Works without any key.

  python rec.py --coins eth --minutes 330        writes <root>/<YYYYMMDD>/<HH>_<stream>_<run>_<part>.parquet (UTC)

Every row has `rt` (our receive time, ms) and `ts` (time given by the sender, ms). Streams:
  book     kind 0 = a level changed, 1 = level of a full snapshot, 2 = trade. side 0 = bid/buy, 1 = ask/sell. size = new total at that price.
           n = running number of the row within a run: sort by rt, n. snap = number of the snapshot a row belongs to (kind 1), src 0 = sent by the exchange, 1 = asked for by us
  quotes   best bid and ask of Binance spot, Binance futures and Coinbase, every change
  trades   Binance spot and futures trades, buy 1 = the buyer was the aggressor
  twap     Chainlink spot and 60 s average from PolyBolt; only when the four keys are in the environment
  markets  slug, tokens, open, close, fee, tick, minimum size, strike, final price, outcome; a new row at every change
  health   one row a minute and stream: rows, silence, delay; also reconnects, jumps in message numbers, clock error
"""
from __future__ import annotations

import argparse
import asyncio
import http.client
import itertools
import json
import multiprocessing as mp
import os
import queue
import time
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import orjson
import pyarrow as pa
import pyarrow.parquet as pq
import websockets

LEN = {"5m": 300, "15m": 900}
CLOB_WS = "wss://ws-subscriptions-clob.polymarket.com/ws/market"
GAMMA = "https://gamma-api.polymarket.com/events?slug="
BOOKS = "https://clob.polymarket.com/book?token_id="
POLYBOLT = "wss://ws-live-v2.polymarket.com/ws"
LEAD_S = 180          # connect this long before a market opens
TAIL_S = 90           # keep listening this long after it closes
RESULT_S = 5400       # look for the official result this long
KEYS = ("POLY_API_KEY", "POLY_API_SECRET", "POLY_API_PASSPHRASE", "CHAINLINK_API_KEY")
I, F, S = pa.int64(), pa.float64(), pa.string()
SCHEMA = {
    "book": [("rt", I), ("ts", I), ("slug", S), ("up", pa.int8()), ("kind", pa.int8()), ("side", pa.int8()), ("price", F), ("size", F),
             ("bid", F), ("ask", F), ("seq", I), ("snap", I), ("src", pa.int8()), ("n", I)],
    "quotes": [("rt", I), ("ts", I), ("x", S), ("coin", S), ("bid", F), ("bidq", F), ("ask", F), ("askq", F)],
    "trades": [("rt", I), ("ts", I), ("x", S), ("coin", S), ("price", F), ("qty", F), ("buy", pa.int8())],
    "twap": [("rt", I), ("ts", I), ("coin", S), ("kind", S), ("value", S), ("seq", I)],
    "markets": [("rt", I), ("slug", S), ("coin", S), ("length", S), ("open", I), ("close", I), ("condition", S), ("up_token", S), ("down_token", S),
                ("fee_rate", F), ("taker_only", pa.bool_()), ("tick", F), ("min_size", F), ("strike", F), ("final", F), ("closed", pa.bool_()), ("outcome", S)],
    "health": [("rt", I), ("event", S), ("stream", S), ("n", I), ("quiet_ms", I), ("delay_ms", F), ("note", S)],
}


def now_ms() -> int:
    return time.time_ns() // 1_000_000


def num(v) -> float | None:
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def slugs(now: float, coins, lead: float = LEAD_S, tail: float = TAIL_S) -> dict[str, tuple[str, str, int, int]]:
    """Markets to record at `now`: slug -> (coin, length, open, close). The open time is the number in the slug."""
    out = {}
    for c in coins:
        for k, n in LEN.items():
            t = int((now - n - tail) // n + 1) * n
            while t <= now + lead:
                out[f"{c}-updown-{k}-{t}"] = (c, k, t, t + n)
                t += n
    return out


def market_row(ev: dict, slug: str, info) -> dict:
    m, meta = ev["markets"][0], ev.get("eventMetadata") or {}
    names, tok = json.loads(m["outcomes"]), json.loads(m["clobTokenIds"])
    price = [num(p) for p in json.loads(m.get("outcomePrices") or "[]")]
    fee, up = m.get("feeSchedule") or {}, names.index("Up")
    done = bool(m.get("closed")) and sorted(price) == [0.0, 1.0]
    return {"slug": slug, "coin": info[0], "length": info[1], "open": info[2] * 1000, "close": info[3] * 1000, "condition": m.get("conditionId"),
            "up_token": tok[up], "down_token": tok[1 - up], "fee_rate": num(fee.get("rate")), "taker_only": fee.get("takerOnly"),
            "tick": num(m.get("orderPriceMinTickSize")), "min_size": num(m.get("orderMinSize")), "strike": num(meta.get("priceToBeat")),
            "final": num(meta.get("finalPrice")), "closed": bool(m.get("closed")), "outcome": names[price.index(1.0)] if done else None}


def clock_offset(tries: int = 6) -> tuple[float, float]:
    """(round trip, our clock minus Binance's clock) in ms, from the fastest of a few requests on one open connection."""
    c, best = http.client.HTTPSConnection("data-api.binance.vision", timeout=15), None
    for i in range(tries):
        a = time.time_ns()
        c.request("GET", "/api/v3/time")
        t = json.loads(c.getresponse().read())["serverTime"]
        b = time.time_ns()
        if i and (best is None or b - a < best[0]):              # the first request also opens the connection: do not use it
            best = (b - a, (a + b) / 2e6 - t)
    c.close()
    return best[0] / 1e6, best[1]


class Store:
    """Rows wait in memory and go to a new Parquet part every minute, so a crash loses at most one minute."""

    def __init__(self, root: Path, run: str):
        self.root, self.run, self.part = Path(root), run, 0
        self.rows: dict[str, list] = defaultdict(list)

    def add(self, table: str, /, **r) -> None:
        r.setdefault("rt", now_ms())
        self.rows[table].append(r)

    def take(self) -> dict:
        rows, self.rows = self.rows, defaultdict(list)
        self.part += 1
        return rows

    def write(self, rows: dict, part: int) -> None:
        for stream, rr in rows.items():
            hours = defaultdict(list)
            for r in rr:
                hours[(r[0] if type(r) is tuple else r["rt"]) // 3_600_000].append(r)
            for h, x in hours.items():
                d = datetime.fromtimestamp(h * 3600, timezone.utc)
                p = self.root / f"{d:%Y%m%d}" / f"{d:%H}_{stream}_{self.run}_{part:05d}.parquet"
                p.parent.mkdir(parents=True, exist_ok=True)
                tmp = p.with_suffix(".tmp")
                sch = pa.schema(SCHEMA[stream])
                tbl = pa.table([pa.array(c, t) for c, t in zip(zip(*x), sch.types)], schema=sch) if type(x[0]) is tuple else pa.Table.from_pylist(x, schema=sch)
                pq.write_table(tbl, tmp, compression="zstd")
                tmp.replace(p)


class Books:
    """Turns Polymarket messages into rows. Runs in its own process, so a busy market cannot delay the receive time."""

    def __init__(self, root: Path, run: str):
        self.st, self.rows = Store(root, run), []
        self.tokens: dict[str, tuple[str, int]] = {}       # token -> (slug, 1 = Up)
        self.seq: dict[str, int] = {}
        self.snap, self.count = 0, itertools.count().__next__
        self.notes: list[tuple] = []
        self.stat = [0, 0, 0, 0.0, 0]                       # rows, longest silence, last receive, sum of delay, messages with a time

    def seen(self, rt: int, ts: int, n: int) -> None:
        s = self.stat
        if s[2]:
            s[1] = max(s[1], rt - s[2])
        s[0] += n
        s[2] = rt
        if ts:
            s[3] += rt - ts
            s[4] += 1

    def snapshot(self, x: dict, rt: int, src: int) -> None:
        slug_up = self.tokens.get(str(x.get("asset_id")))
        if not slug_up:
            return
        self.snap += 1
        ts, bids, asks = int(x.get("timestamp") or 0), x.get("bids") or [], x.get("asks") or []
        for side, lv in ((0, bids), (1, asks)):
            for v in lv or [{"price": None, "size": 0}]:   # an empty side is kept as one row without a price
                self.rows.append((rt, ts, *slug_up, 1, side, num(v["price"]), num(v["size"]), None, None, None, self.snap, src, self.count()))
        if src == 0:
            self.seen(rt, ts, len(bids) + len(asks))

    def message(self, x: dict, rt: int) -> list[str]:
        """Store one message. Returns the tokens whose message numbers jumped."""
        et, ts, jumps = x.get("event_type"), int(x.get("timestamp") or 0), []
        if et == "price_change":
            pcs = x.get("price_changes") or []
            for p in pcs:
                tok = p.get("asset_id")
                slug_up = self.tokens.get(tok)
                if not slug_up:
                    continue
                q = int(p["seq"]) if p.get("seq") is not None else None
                if q is not None:
                    old = self.seq.get(tok)
                    if old is not None and q > old + 1:
                        jumps.append(tok)
                        self.notes.append(("jump", slug_up[0], f"{old} to {q}", q - old - 1))
                    self.seq[tok] = max(q, old or 0)
                self.rows.append((rt, ts, *slug_up, 0, 0 if p.get("side") == "BUY" else 1, num(p.get("price")), num(p.get("size")), num(p.get("best_bid")), num(p.get("best_ask")), q, None, 0, self.count()))
            self.seen(rt, ts, len(pcs))
        elif et == "book":
            self.snapshot(x, rt, 0)
        elif et == "last_trade_price":
            slug_up = self.tokens.get(str(x.get("asset_id")))
            if slug_up:
                self.rows.append((rt, ts, *slug_up, 2, 0 if x.get("side") == "BUY" else 1, num(x.get("price")), num(x.get("size")), None, None, None, None, 0, self.count()))
                self.seen(rt, ts, 1)
        elif et == "tick_size_change":
            slug_up = self.tokens.get(str(x.get("asset_id")))
            self.notes.append(("tick", slug_up[0] if slug_up else "?", f"{x.get('old_tick_size')} to {x.get('new_tick_size')}", 0))
        return jumps

    def write(self) -> None:
        rows, self.rows = self.rows, []
        self.st.part += 1
        if rows:
            self.st.write({"book": rows}, self.st.part)


def book_process(inq, outq, root: Path, run: str) -> None:
    b = Books(root, run)
    while True:
        k, *a = inq.get()
        if k == "raw":
            jumps = [j for rt, msg in a[0] for d in (orjson.loads(msg),) for x in (d if isinstance(d, list) else [d]) for j in b.message(x, rt)]
            if jumps:
                outq.put(("jumps", jumps))
        elif k == "token":
            b.tokens[a[0]] = a[1]
        elif k == "forget":
            b.tokens.pop(a[0], None)
            b.seq.pop(a[0], None)
        elif k == "fresh":                                   # a new connection starts with a full book: numbers may jump
            b.seq.pop(a[0], None)
        elif k == "asked":
            b.snapshot(a[0], a[1], 1)
        if k in ("minute", "stop"):
            b.write()
            outq.put(("minute", b.stat[:], b.notes))
            b.stat[0], b.stat[1], b.stat[3], b.stat[4], b.notes = 0, 0, 0.0, 0, []
            if k == "stop":
                return


class Recorder:
    def __init__(self, coins, root: Path, run: str):
        self.coins, self.root, self.run_name, self.st = coins, Path(root), run, Store(root, run)
        self.meta: dict[str, dict] = {}
        self.info: dict[str, tuple] = {}
        self.conn: dict[str, asyncio.Task] = {}
        self.raw: list[tuple[int, str]] = []
        self.inq, self.outq = mp.Queue(), mp.Queue()
        self.stat = defaultdict(lambda: [0, 0, 0, 0.0, 0])  # stream -> rows, longest silence, last receive, sum of delay, messages with a time

    # ---------------------------------------------- small helpers
    def note(self, event: str, stream: str, text: str = "", n: int = 0) -> None:
        self.st.add("health", event=event, stream=stream, n=n, note=str(text)[:300])
        if event != "minute":
            print(f"{datetime.now(timezone.utc):%H:%M:%S} {event} {stream} {str(text)[:140]}", flush=True)

    def seen(self, stream: str, rt: int, ts: int | None, n: int = 1) -> None:
        s = self.stat[stream]
        if s[2]:
            s[1] = max(s[1], rt - s[2])
        s[0] += n
        s[2] = rt
        if ts:
            s[3] += rt - ts
            s[4] += 1

    @staticmethod
    def fetch(url: str):
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15) as r:
            return orjson.loads(r.read())

    async def get(self, url: str):
        return await asyncio.to_thread(self.fetch, url)

    # ---------------------------------------------- Polymarket books
    def push(self) -> None:
        if self.raw:
            raw, self.raw = self.raw, []
            self.inq.put(("raw", raw))

    def tell(self, *item) -> None:
        self.push()                                              # keep the order: messages that came first go first
        self.inq.put(item)

    async def handover(self) -> None:
        """Every half second: messages to the book process, its answers back."""
        while True:
            await asyncio.sleep(0.5)
            self.push()
            self.answers()
            if not self.worker.is_alive():
                raise RuntimeError("book process ended")

    def answers(self) -> None:
        while True:
            try:
                k, *a = self.outq.get_nowait()
            except queue.Empty:
                return
            if k == "jumps":
                asyncio.create_task(self.resync(a[0]))
            else:
                s = a[0]
                self.st.add("health", event="minute", stream="book", n=s[0], quiet_ms=s[1] if s[0] else 60_000, delay_ms=s[3] / s[4] if s[4] else None)
                for event, slug, text, n in a[1]:
                    self.note(event, slug, text, n)

    async def resync(self, tokens) -> None:
        for t in set(tokens):
            try:
                x = await self.get(BOOKS + t)
                self.tell("asked", x, now_ms())
            except Exception as e:  # noqa: BLE001
                self.note("resync_failed", "book", repr(e))

    async def market(self, slug: str) -> None:
        """One connection per market. A lost connection starts again and the exchange sends a full book."""
        m, wait = self.meta[slug], 0.5
        toks = [m["up_token"], m["down_token"]]
        while True:
            try:
                async with websockets.connect(CLOB_WS, ping_interval=None, max_size=None, open_timeout=15, compression=None, max_queue=256) as ws:
                    await ws.send(json.dumps({"assets_ids": toks, "type": "market"}))
                    for t in toks:
                        self.tell("fresh", t)
                    ping = heard = time.monotonic()
                    while True:
                        try:
                            msg = await asyncio.wait_for(ws.recv(), 5)
                        except asyncio.TimeoutError:
                            msg = None
                        t = time.monotonic()
                        if msg is not None:
                            heard, wait = t, 0.5
                        elif t - heard > 30:                     # not even a PONG
                            raise ConnectionError("silent for 30 s")
                        if t - ping > 9:
                            await ws.send("PING")
                            ping = t
                        if msg is None or msg[:1] not in ("[", "{", b"[", b"{"):
                            continue
                        self.raw.append((now_ms(), msg))
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001
                if "resolved" in str(e):                          # normal end: the exchange closes a settled market
                    return
                self.note("reconnect", slug, repr(e))
                await asyncio.sleep(wait)
                wait = min(wait * 2, 15)

    async def plan(self) -> None:
        """Every 5 s: find new markets, open and close connections, look for strikes and results."""
        last: dict[str, float] = {}
        while True:
            now = time.time()
            want = slugs(now, self.coins)
            self.info.update(want)
            for slug, info in list(self.info.items()):
                m = self.meta.get(slug)
                if now > info[3] + RESULT_S or (m and m["outcome"] and m["final"] is not None):
                    if now > info[3] + TAIL_S:
                        if not (m and m["outcome"]):
                            self.note("no_result", slug)
                        for t in (m["up_token"], m["down_token"]) if m else ():
                            self.tell("forget", t)
                        self.info.pop(slug)
                        self.meta.pop(slug, None)
                    continue
                need = m is None or (m["strike"] is None and now > info[2]) or now > info[3] + 5
                if not need or now - last.get(slug, 0) < (5 if m is None else 15 if now < info[3] + 300 else 60):
                    continue
                last[slug] = now
                try:
                    ev = await self.get(GAMMA + slug)
                    if not ev:
                        continue
                    r = market_row(ev[0], slug, info)
                    if r != m:
                        if m is None:
                            self.tell("token", r["up_token"], (slug, 1))
                            self.tell("token", r["down_token"], (slug, 0))
                        self.meta[slug] = r
                        self.st.add("markets", **r)
                except Exception as e:  # noqa: BLE001
                    self.note("market_error", slug, repr(e))
            for slug in want:
                if slug in self.meta and slug not in self.conn:
                    self.conn[slug] = asyncio.create_task(self.market(slug))
            for slug in [s for s in self.conn if s not in want]:
                self.conn.pop(slug).cancel()
            last = {k: v for k, v in last.items() if k in self.info}
            await asyncio.sleep(5)

    # ---------------------------------------------- prices
    def binance(self, x: str):
        def handle(m: dict, rt: int) -> None:
            d = m.get("data") or {}
            coin = str(d.get("s", ""))[:3].lower()
            if d.get("e") == "aggTrade":
                self.st.add("trades", rt=rt, ts=d["T"], x=x, coin=coin, price=float(d["p"]), qty=float(d["q"]), buy=0 if d["m"] else 1)
                self.seen(x + "_trades", rt, d["E"])
            elif "B" in d and "A" in d:
                ts = d.get("E")                                  # Binance spot sends no time with its best prices
                self.st.add("quotes", rt=rt, ts=ts, x=x, coin=coin, bid=float(d["b"]), bidq=float(d["B"]), ask=float(d["a"]), askq=float(d["A"]))
                self.seen(x + "_quotes", rt, ts)
        return handle

    def coinbase(self, m: dict, rt: int) -> None:
        if m.get("type") == "ticker":
            ts = int(datetime.fromisoformat(m["time"].replace("Z", "+00:00")).timestamp() * 1000)
            self.st.add("quotes", rt=rt, ts=ts, x="coinbase", coin=m["product_id"][:3].lower(), bid=num(m["best_bid"]), bidq=num(m["best_bid_size"]),
                        ask=num(m["best_ask"]), askq=num(m["best_ask_size"]))
            self.seen("coinbase_quotes", rt, ts)

    def polybolt(self, m: dict, rt: int) -> None:
        if m.get("op") == "error":
            self.note("polybolt_error", "twap", m.get("code"))
        ch = str(m.get("channel", ""))
        if not ch.startswith("price.crypto"):
            return
        p = m.get("payload")
        for q in p if isinstance(p, list) else [p] if isinstance(p, dict) else []:
            for v in q.get("data") if isinstance(q.get("data"), list) else [q]:
                val, ts = v.get("full_accuracy_value") or v.get("value"), v.get("timestamp") or m.get("ts")
                if val is not None:
                    self.st.add("twap", rt=rt, ts=ts, coin=str(v.get("symbol") or q.get("symbol") or "")[:3], kind="avg60" if ch.endswith("twap") else "spot", value=str(val), seq=m.get("seq"))
                    self.seen("twap", rt, ts)

    async def feed(self, name: str, url: str, subs: list, handle, quiet: float = 60) -> None:
        wait = 1.0
        while True:
            try:
                async with websockets.connect(url, max_size=None, open_timeout=15) as ws:
                    for s in subs:
                        await ws.send(json.dumps(s))
                        if s.get("op") == "auth":
                            a = orjson.loads(await asyncio.wait_for(ws.recv(), 15))
                            if a.get("op") != "authed":
                                raise PermissionError(f"login refused: {a.get('code')}")
                    while True:
                        msg = await asyncio.wait_for(ws.recv(), quiet)
                        rt = now_ms()
                        handle(orjson.loads(msg), rt)
                        wait = 1.0
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001
                self.note("reconnect", name, repr(e))
                await asyncio.sleep(wait)
                wait = min(wait * 2, 60)

    # ---------------------------------------------- housekeeping
    async def clock(self) -> None:
        """Our clock against Binance's clock; half of the round trip is taken off."""
        while True:
            try:
                trip, off = await asyncio.to_thread(clock_offset)
                self.st.add("health", event="clock", stream="binance", delay_ms=off, note=f"round trip {trip:.0f} ms")
            except Exception as e:  # noqa: BLE001
                self.note("clock_error", "binance", repr(e))
            await asyncio.sleep(600)

    async def verify(self) -> None:
        """Every 5 minutes ask for a full book of each live market, so a replay can be compared with it."""
        while True:
            await asyncio.sleep(300)
            now = time.time()
            await self.resync([m["up_token"] for s, m in self.meta.items() if self.info[s][2] < now < self.info[s][3] - 5])

    async def minute(self) -> None:
        while True:
            await asyncio.sleep(60 - time.time() % 60)
            for k, s in list(self.stat.items()):
                quiet = max(s[1], now_ms() - s[2])
                self.st.add("health", event="minute", stream=k, n=s[0], quiet_ms=quiet, delay_ms=s[3] / s[4] if s[4] else None)
                s[0], s[1], s[3], s[4] = 0, 0, 0.0, 0
            print(f"{datetime.now(timezone.utc):%H:%M} rows", {k: len(v) for k, v in self.st.rows.items()}, "connections", len(self.conn), flush=True)
            self.tell("minute")
            rows = self.st.take()
            await asyncio.to_thread(self.st.write, rows, self.st.part)

    async def run(self, minutes: float) -> None:
        sym = [c + "usdt" for c in self.coins]
        streams = "/".join(f"{s}@{k}" for s in sym for k in ("bookTicker", "aggTrade"))
        self.worker = mp.Process(target=book_process, args=(self.inq, self.outq, self.root, self.run_name), daemon=True)
        self.worker.start()
        jobs = [self.handover(), self.plan(), self.clock(), self.verify(), self.minute(),
                self.feed("binance_spot", "wss://data-stream.binance.vision/stream?streams=" + streams, [], self.binance("binance_spot")),
                self.feed("binance_fut_quotes", "wss://fstream.binance.com/public/stream?streams=" + "/".join(s + "@bookTicker" for s in sym), [], self.binance("binance_fut")),
                self.feed("binance_fut_trades", "wss://fstream.binance.com/market/stream?streams=" + "/".join(s + "@aggTrade" for s in sym), [], self.binance("binance_fut")),
                self.feed("coinbase", "wss://ws-feed.exchange.coinbase.com", [{"type": "subscribe", "product_ids": [c.upper() + "-USD" for c in self.coins],
                                                                                "channels": ["ticker"]}], self.coinbase)]
        key = [os.environ.get(k) for k in KEYS]
        if all(key):
            subs = [{"channel": ch, "filter": {"symbol": c + "usd", "provider": "chainlink", **w}} for c in self.coins
                    for ch, w in (("price.crypto", {}), ("price.crypto.twap", {"window_seconds": 60}))]
            jobs.append(self.feed("polybolt", POLYBOLT, [{"op": "auth", "rid": "a1", "auth": {"apiKey": key[0], "secret": key[1], "passphrase": key[2]},
                                                          "chainlink_api_key": key[3]}, {"op": "subscribe", "rid": "s1", "subscriptions": subs}], self.polybolt))
        else:
            self.note("twap_off", "twap", "no Chainlink key: only the official start and end prices are stored")
        tasks = [asyncio.create_task(j) for j in jobs]
        try:
            end = time.time() + minutes * 60
            while time.time() < end:
                await asyncio.sleep(min(5, max(0.1, end - time.time())))
                for t in tasks:
                    if t.done():
                        t.result()                                # a dead job must stop the program loudly
                        raise RuntimeError("a job ended")
        finally:
            for t in [*tasks, *self.conn.values()]:
                t.cancel()
            await asyncio.gather(*tasks, *self.conn.values(), return_exceptions=True)
            self.tell("stop")
            await asyncio.to_thread(self.worker.join, 120)
            self.answers()
            rows = self.st.take()
            self.st.write(rows, self.st.part)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--coins", default="eth", help="comma list, for example btc,eth")
    ap.add_argument("--minutes", type=float, default=330)
    ap.add_argument("--root", type=Path, default=Path("data/live"))
    a = ap.parse_args()
    asyncio.run(Recorder(a.coins.split(","), a.root, os.environ.get("GITHUB_RUN_ID") or f"pc{int(time.time())}").run(a.minutes))
