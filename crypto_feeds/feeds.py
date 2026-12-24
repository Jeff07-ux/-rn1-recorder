"""Read-only recorder of free Bitcoin data for the fair price and the bad-fill model. No orders, no accounts, no keys.

  python feeds.py --minutes 330        writes data/recorder/<YYYYMMDD>/<HH>_<stream>.jsonl.gz (UTC); `rt` is our receive time

Streams
  spot_trades, fut_trades   Binance spot and futures trades of BTCUSDT: ts (exchange ms), p, q, buy (1 = the buyer was aggressive)
  liquidations              Binance, Bybit, OKX; `side` as each exchange reports it (Binance and OKX: side of the closing order, Bybit: side of the position)
  funding                   mark price, index, funding rate (Binance, Bybit), open interest (Bybit)
  dvol, options, chain      Deribit: volatility index; option mark volatility every 10 s (expiry within 10 days, changes only); full option table every 5 min
  settle                    the Chainlink prices Polymarket settled its Up / Down markets on, published after each market
  calendar                  economic events of the week (USD), every 6 hours
  health                    messages per stream and minute
Polymarket order books are recorded by record-btc.yml.
"""
from __future__ import annotations

import argparse
import asyncio
import gzip
import json
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import aiohttp

GAMMA = "https://gamma-api.polymarket.com/events"
DERIBIT = "https://www.deribit.com/api/v2/public/get_book_summary_by_currency?currency=BTC&kind=option"
CALENDAR = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"
LENGTHS = {"5m": 300, "15m": 900, "1h": 3600, "4h": 14400}
NEAR_DAYS, QUIET_S = 10, 60


def binance(kind: str):
    def handle(m: dict) -> list:
        d = m.get("data") or {}
        e = d.get("e")
        if e == "aggTrade":
            return [(f"{kind}_trades", {"ts": d["T"], "p": float(d["p"]), "q": float(d["q"]), "buy": 0 if d["m"] else 1})]
        if e == "forceOrder":
            o = d["o"]
            return [("liquidations", {"x": "binance", "ts": o["T"], "s": o["s"], "side": o["S"], "q": float(o["q"]), "p": float(o.get("ap") or o["p"])})]
        if e == "markPriceUpdate":
            return [("funding", {"x": "binance", "ts": d["E"], "mark": float(d["p"]), "index": float(d["i"]), "rate": float(d["r"]), "next": d["T"]})]
        return []
    return handle


def bybit():
    state: dict = {}
    last = 0

    def handle(m: dict) -> list:
        nonlocal last
        topic = str(m.get("topic", ""))
        if topic.startswith("allLiquidation"):
            return [("liquidations", {"x": "bybit", "ts": x["T"], "s": x["s"], "side": x["S"], "q": float(x["v"]), "p": float(x["p"])}) for x in m["data"]]
        if topic.startswith("tickers"):
            state.update({k: v for k, v in m["data"].items() if v not in (None, "")})
            if m["ts"] - last < 1000 or "fundingRate" not in state:
                return []
            last = m["ts"]
            return [("funding", {"x": "bybit", "ts": last, "mark": float(state["markPrice"]), "index": float(state["indexPrice"]), "rate": float(state["fundingRate"]),
                                 "next": int(state["nextFundingTime"]), "oi": float(state["openInterest"])})]
        return []
    return handle


def okx(m: dict) -> list:
    if (m.get("arg") or {}).get("channel") != "liquidation-orders":
        return []
    return [("liquidations", {"x": "okx", "ts": int(d["ts"]), "s": i["instId"], "side": d["side"], "pos": d.get("posSide"), "q": float(d["sz"]), "p": float(d["bkPx"])})
            for i in m.get("data") or [] if i["instId"].startswith("BTC-") for d in i["details"]]


def deribit_index(m: dict) -> list:
    p = m.get("params") or {}
    return [("dvol", {"ts": p["data"]["timestamp"], "v": p["data"]["volatility"]})] if str(p.get("channel", "")).startswith("deribit_volatility_index") else []


class Options:
    """Latest mark volatility of every option; `take` returns the near ones that changed since the last call."""

    def __init__(self) -> None:
        self.changed: dict[str, tuple] = {}

    def see(self, m: dict) -> list:
        p = m.get("params") or {}
        if str(p.get("channel", "")).startswith("markprice.options"):
            for x in p["data"]:
                self.changed[x["instrument_name"]] = (x["iv"], x["mark_price"])
            return []
        return deribit_index(m)

    def take(self, now: float) -> list:
        out = []
        for name, (iv, mark) in self.changed.items():
            days = (datetime.strptime(name.split("-")[1], "%d%b%y").replace(tzinfo=timezone.utc).timestamp() + 8 * 3600 - now) / 86400       # expiry 08:00 UTC
            if 0 < days <= NEAR_DAYS:
                out.append([name, iv, mark])
        self.changed.clear()
        return out


def settlement(ev: dict) -> dict | None:
    d = ev.get("eventMetadata") or {}
    if d.get("priceToBeat") is None or d.get("finalPrice") is None:
        return None
    m = (ev.get("markets") or [{}])[0]
    return {"slug": ev["slug"], "start": d["priceToBeat"], "end": d["finalPrice"], "outcome": json.loads(m.get("outcomePrices") or "[]"), "closed": m.get("closedTime")}


def ended_slugs(now: float, back_s: float = 5400) -> list[str]:
    """Up / Down markets that ended within the last `back_s` seconds; the number in the slug is the start."""
    return [f"btc-updown-{k}-{int(e - n)}" for k, n in LENGTHS.items() for e in range(int(now // n * n), int(now - back_s), -n)]


class Writer:
    def __init__(self, root: Path):
        self.root, self.files, self.count, self.hour = Path(root), {}, Counter(), None

    def put(self, stream: str, rec: dict, now: float | None = None) -> None:
        now = time.time() if now is None else now
        day, hh = datetime.fromtimestamp(now, timezone.utc).strftime("%Y%m%d %H").split()
        if (day, hh) != self.hour:
            self.close()
            self.hour = (day, hh)
        f = self.files.get((day, hh, stream))
        if f is None:
            (self.root / day).mkdir(parents=True, exist_ok=True)
            f = self.files[day, hh, stream] = gzip.open(self.root / day / f"{hh}_{stream}.jsonl.gz", "at", compresslevel=6, encoding="utf8")
        f.write(json.dumps({"rt": round(now, 4), **rec}, separators=(",", ":")) + "\n")
        self.count[stream] += 1

    def flush(self) -> None:
        for f in self.files.values():
            f.flush()

    def close(self) -> None:
        for f in self.files.values():
            f.close()
        self.files = {}


async def listen(s: aiohttp.ClientSession, name: str, url: str, sub, handle, w: Writer) -> None:
    wait = 1
    while True:
        try:
            async with s.ws_connect(url, heartbeat=15, max_msg_size=2 ** 24) as ws:
                if sub:
                    await ws.send_str(json.dumps(sub))
                while True:
                    m = await ws.receive(timeout=QUIET_S)
                    if m.type != aiohttp.WSMsgType.TEXT:
                        raise ConnectionError(f"{m.type.name} {str(m.data)[:80]}")
                    if m.data[:1] != "{":
                        continue
                    for stream, rec in handle(json.loads(m.data)):
                        w.put(stream, rec)
                    wait = 1
        except asyncio.CancelledError:
            raise
        except Exception as e:  # noqa: BLE001
            w.put("health", {"k": "reconnect", "feed": name, "err": repr(e)[:150]})
            print(f"{name}: {e!r}"[:170], flush=True)
            await asyncio.sleep(wait)
            wait = min(wait * 2, 60)


async def get(s: aiohttp.ClientSession, url: str, **params):
    async with s.get(url, params=params or None, timeout=aiohttp.ClientTimeout(total=20)) as r:
        r.raise_for_status()
        return await r.json(content_type=None)


async def every(seconds: float, job, name: str, w: Writer) -> None:
    while True:
        t = time.time()
        try:
            await job()
        except asyncio.CancelledError:
            raise
        except Exception as e:  # noqa: BLE001
            w.put("health", {"k": "error", "feed": name, "err": repr(e)[:150]})
            print(f"{name}: {e!r}"[:170], flush=True)
        await asyncio.sleep(max(1.0, seconds - (time.time() - t)))


async def main(minutes: float, root: Path) -> None:
    w, options, done, before = Writer(root), Options(), set(), Counter()
    async with aiohttp.ClientSession(headers={"User-Agent": "Mozilla/5.0"}) as s:
        async def near():
            if x := options.take(time.time()):
                w.put("options", {"o": x})

        async def chain():
            keep = ("instrument_name", "bid_price", "ask_price", "mark_price", "mark_iv", "underlying_price", "open_interest", "volume")
            w.put("chain", {"cols": keep, "o": [[x.get(k) for k in keep] for x in (await get(s, DERIBIT))["result"]]})

        async def settled():
            for slug in ended_slugs(time.time()):
                if slug not in done:
                    for ev in await get(s, GAMMA, slug=slug):
                        if r := settlement(ev):
                            w.put("settle", r)
                            done.add(slug)
                    await asyncio.sleep(.1)

        async def calendar():
            w.put("calendar", {"events": [x for x in await get(s, CALENDAR) if x.get("country") == "USD"]})

        async def health():
            w.put("health", {"k": "minute", "n": {k: v - before[k] for k, v in w.count.items() if v > before[k]}})
            before.update({k: v - before[k] for k, v in w.count.items()})
            w.flush()
            print(datetime.now(timezone.utc).strftime("%H:%M"), dict(w.count), flush=True)

        fut = "wss://fstream.binance.com/market/stream?streams=btcusdt@aggTrade/btcusdt@forceOrder/btcusdt@markPrice@1s"
        tasks = [asyncio.create_task(x) for x in (
            listen(s, "binance_spot", "wss://data-stream.binance.vision/stream?streams=btcusdt@aggTrade", None, binance("spot"), w),
            listen(s, "binance_fut", fut, None, binance("fut"), w),
            listen(s, "bybit", "wss://stream.bybit.com/v5/public/linear", {"op": "subscribe", "args": ["allLiquidation.BTCUSDT", "tickers.BTCUSDT"]}, bybit(), w),
            listen(s, "okx", "wss://ws.okx.com:443/ws/v5/public", {"op": "subscribe", "args": [{"channel": "liquidation-orders", "instType": "SWAP"}, {"channel": "tickers", "instId": "BTC-USDT-SWAP"}]}, okx, w),
            listen(s, "deribit", "wss://www.deribit.com/ws/api/v2", {"jsonrpc": "2.0", "id": 1, "method": "public/subscribe",
                   "params": {"channels": ["deribit_volatility_index.btc_usd", "markprice.options.btc_usd"]}}, options.see, w),
            every(10, near, "options", w), every(300, chain, "chain", w), every(60, settled, "settle", w), every(21600, calendar, "calendar", w), every(60, health, "health", w))]
        try:
            await asyncio.sleep(minutes * 60)
        finally:
            for t in tasks:
                t.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)
            w.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=330)
    ap.add_argument("--root", type=Path, default=Path("data/recorder"))
    a = ap.parse_args()
    asyncio.run(main(a.minutes, a.root))
