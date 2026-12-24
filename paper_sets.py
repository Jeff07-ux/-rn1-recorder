"""Live paper test of range sets on Polymarket's daily Bitcoin and Ethereum markets: three $500 accounts, no real orders, no wallet.

python paper_sets.py run --hours 5.4 --out DIR [--max-mb 50]
Reads the public Polymarket stream (books and trades), public market lists and Binance prices. Rules: sets_account.py. Files: state.json, log.csv, balance.csv.
"""
from __future__ import annotations

import argparse
import asyncio
import csv
import json
import os
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

import sets_rule as R
from sets_account import Engine

NY = ZoneInfo("America/New_York")
GAMMA, WS = "https://gamma-api.polymarket.com", "wss://ws-subscriptions-clob.polymarket.com/ws/market"
UNTIL = 1802278800                                           # 2027-02-10 17:00 UTC: 45 full days and some spare; same value in paper-sets.yml and watchdog.yml
LOG = ["t", "account", "set", "what", "bet", "shares", "price", "fair", "profit", "waited", "end"]
BAL = ["t", "account", "cash", "open_sets", "at_cost", "if_sold_now"]


def utc(t: float) -> str:
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def noons(now: float) -> list:
    """New York dates whose noon is the next one or at most 24 hours and 10 minutes away."""
    d, out = datetime.fromtimestamp(now, NY).date(), []
    for k in range(3):
        x = d + timedelta(k)
        n = datetime(x.year, x.month, x.day, 12, tzinfo=NY).timestamp()
        if now < n <= now + 87000 and n <= UNTIL - 86400:      # the last day leaves a day for its payouts
            out.append(x)
    return out


class Web:
    def __init__(self):
        self.s, self.bytes = requests.Session(), 0
        self.s.headers["User-Agent"] = "Mozilla/5.0"

    def get(self, url: str, **params):
        r = self.s.get(url, params=params, timeout=15)
        r.raise_for_status()
        self.bytes += len(r.content) // 4                    # answers are compressed about 4 times or more
        return r.json()

    def event(self, coin: str, kind: str, d) -> dict | None:
        base = f"{coin}-{kind}-on-{d.strftime('%B').lower()}-{d.day}"
        for slug in (f"{base}-{d.year}", base):
            for e in self.get(GAMMA + "/events", slug=slug):
                if datetime.fromtimestamp(R.when(e["endDate"]), NY).date() == d:
                    return e
        return None

    def markets(self, now: float) -> list:
        out = []
        for d in noons(now):
            for coin in R.COINS:
                for kind in ("above", "price"):
                    e = self.event(coin, kind, d)
                    out += R.parse(e, coin) if e else []
        return out

    def spots(self) -> dict:
        p = {x["symbol"]: float(x["price"]) for x in self.get("https://data-api.binance.vision/api/v3/ticker/price", symbols=json.dumps(list(R.COINS.values()), separators=(",", ":")))}
        return {c: p[s] for c, s in R.COINS.items()}

    def results(self, ids: list) -> dict:
        """{market: what one Yes share paid}, only for markets with a final result."""
        out = {}
        for k in range(0, len(ids), 20):
            for m in self.get(GAMMA + "/markets", condition_ids=ids[k:k + 20], closed="true", limit=100):
                p = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
                if m.get("closed") and len(p) == 2 and abs(sum(p) - 1) < 1e-9 and p[0] in (0., .5, 1.):
                    out[m["conditionId"].lower()] = p[0]
        return out


class Bot:
    def __init__(self, out: Path, web, now: float, seed: int | None = None):
        self.d, self.web = Path(out), web
        self.d.mkdir(parents=True, exist_ok=True)
        f = self.d / "state.json"
        s = json.loads(f.read_text()) if f.exists() else {}
        self.e = Engine(s.get("engine"), seed)
        self.meta = s.get("meta") or dict(began=now, good=0, bad=0, last=now, lines=0, bal=0)
        self.meta["bad"] += max(0, int(now - self.meta["last"]))        # time without a running bot counts as missing
        self.meta["last"] = now
        self.fills = {}
        self.toks, self.stat = {}, dict(msgs=0, trades=0, reconnects=0, bytes=0, lag=0.)
        self._trim(self.d / "log.csv", self.meta["lines"])
        self._trim(self.d / "balance.csv", self.meta["bal"])
        self.map()

    @staticmethod
    def _trim(f: Path, n: int) -> None:
        """Lines written after the last saved state belong to work that is done again."""
        if f.exists():
            L = f.read_text(encoding="utf-8").splitlines(True)
            if len(L) > n + 1:
                f.write_text("".join(L[:n + 1]), encoding="utf-8")

    def map(self) -> None:
        self.toks = {t: (m["id"], y) for m in self.e.M.values() for y, t in enumerate(m["toks"])}

    def refresh(self, now: float, M: list) -> bool:
        """Take a new market list; True when the stream has to be opened again."""
        if not M:
            return False
        old = set(self.live(now))
        self.e.now = max(self.e.now, now)
        self.e.watch(M, R.build(M))
        self.map()
        return set(self.live(now)) != old

    def live(self, now: float) -> list:
        return sorted(t for t, (i, _) in self.toks.items() if self.e.M[i]["end"] > now)

    # ---------------------------------------------------------------- stream
    def message(self, x: dict, now: float) -> None:
        ty = x.get("event_type")
        self.stat["msgs"] += 1
        if ty == "book" and x.get("asset_id") in self.toks:
            i, y = self.toks[x["asset_id"]]
            if y == 0:
                self.e.step(now)
                self.e.books[i].full(*([(float(z["price"]), float(z["size"])) for z in x.get(k) or []] for k in ("bids", "asks")))
        elif ty == "price_change":
            for c in x.get("price_changes") or []:
                i, y = self.toks.get(c.get("asset_id"), (None, 1))
                if y == 0:                                   # the same change comes for Yes and for No
                    self.e.books[i].change("b" if c["side"] == "BUY" else "a", float(c["price"]), float(c["size"]))
        elif ty == "last_trade_price" and x.get("asset_id") in self.toks:
            i, token = self.toks[x["asset_id"]]
            y, p = R.side(token, x["side"], float(x["price"]))
            n, key = float(x["size"]), (x["timestamp"], i, y)
            f = self.fills.setdefault(key, [now, 0., 0.])    # pieces of one order carry the same time
            f[1], f[2] = f[1] + n * p, f[2] + n
            self.stat["lag"] += now - int(x["timestamp"]) / 1000

    def orders(self, now: float) -> None:
        """Give finished orders to the engine at their average price, as Polymarket's trade list and the backtest show them."""
        for key in [k for k, f in self.fills.items() if f[0] <= now - .2]:
            t, cost, n = self.fills.pop(key)
            if n > 0:
                self.stat["trades"] += 1
                self.e.trade(t, key[1], key[2], cost / n)

    def lost(self) -> None:
        for b in self.e.books.values():
            b.lost()

    def second(self, now: float) -> None:
        self.orders(now)
        self.e.step(now)
        ends = [m["end"] for m in self.e.M.values() if m["end"] > now]
        good = bool(ends) and all(self.e.books[i].ok for i, m in self.e.M.items() if m["end"] > now) and all(self.e.price(c) for c in R.COINS)
        k = int(now) - int(self.meta["last"])
        self.meta["good" if good else "bad"] += max(0, k)
        self.meta["last"] = max(self.meta["last"], now)

    def due(self, now: float) -> list:
        """Ended markets in which a set still waits for its payout."""
        out = set()
        for a in self.e.acc.values():
            for x in a["sets"]:
                s = self.e.S[x["key"]]
                if x["state"] == "hold" and s["end"] < now:
                    out |= {i for q, (i, _) in enumerate(s["legs"]) if x["paid"][q] is None}
        return sorted(out)

    def pay(self, now: float, results: dict) -> None:
        for i, v in results.items():
            self.e.settle(now, i, v)

    # ---------------------------------------------------------------- files
    def _add(self, name: str, head: list, rows: list) -> None:
        f, new = self.d / name, not (self.d / name).exists()
        with f.open("a", newline="", encoding="utf-8") as o:
            w = csv.writer(o, lineterminator="\n")
            if new:
                w.writerow(head)
            w.writerows(rows)

    def balance(self, now: float) -> None:
        rows = []
        for n, a in self.e.acc.items():
            rows.append([utc(now), n, round(a["cash"], 4), sum(x["size"] > 0 for x in a["sets"]), round(self.e.worth(a), 4), round(self.e.now_value(a, n), 4)])
        self._add("balance.csv", BAL, rows)
        self.meta["bal"] += len(rows)

    def save(self) -> None:
        rows, self.e.log = self.e.log, []
        if rows:
            self._add("log.csv", LOG, [[utc(x["t"]) if k == "t" else round(x[k], 5) if isinstance(x[k], float) else x[k] for k in LOG] for x in rows])
            self.meta["lines"] += len(rows)
        for v in self.e.vol.values():
            v.trim(self.e.now)
        tmp = self.d / "state.tmp"
        tmp.write_text(json.dumps(dict(engine=self.e.dump(), meta=self.meta)))
        os.replace(tmp, self.d / "state.json")

    # ---------------------------------------------------------------- live
    async def stream(self) -> None:
        import websockets
        wait = 1.
        while True:
            toks = self.live(time.time())
            try:
                if not toks:
                    await asyncio.sleep(5)
                    continue
                async with websockets.connect(WS, ping_interval=None, max_size=None, open_timeout=20) as ws:
                    await ws.send(json.dumps({"assets_ids": toks, "type": "market"}))
                    ping = heard = time.monotonic()
                    while True:
                        try:
                            msg = await asyncio.wait_for(ws.recv(), 5)
                            heard, wait = time.monotonic(), 1.
                        except asyncio.TimeoutError:
                            msg = None
                        if time.monotonic() - ping > 9:
                            await ws.send("PING")
                            ping = time.monotonic()
                        if time.monotonic() - heard > 30:
                            raise ConnectionError("silent for 30 seconds")
                        if msg and msg != "PONG":
                            self.stat["bytes"] += len(msg)
                            d = json.loads(msg)
                            for x in d if isinstance(d, list) else [d]:
                                self.message(x, time.time())
            except asyncio.CancelledError:
                self.lost()
                raise
            except Exception as err:  # noqa: BLE001 - reconnect after any failure
                self.stat["reconnects"] += 1
                print(utc(time.time()), "stream", type(err).__name__, str(err)[:150], flush=True)
            self.lost()
            await asyncio.sleep(wait)
            wait = min(2 * wait, 30)

    async def every(self, seconds: float, f, first: bool = True) -> None:
        wait = 0 if first else seconds
        while True:
            if wait:
                await asyncio.sleep(wait)
            wait = seconds
            try:
                await f()
            except asyncio.CancelledError:
                raise
            except Exception as err:  # noqa: BLE001 - that round does nothing
                wait = min(seconds, 15)
                print(utc(time.time()), f.__name__, type(err).__name__, str(err)[:150], flush=True)

    async def run(self, hours: float, max_mb: float | None) -> None:
        stop, sock = time.time() + hours * 3600, None
        web = Web()                                          # own connection for prices, so a slow list never delays them

        async def spots():
            for c, p in (await asyncio.to_thread(web.spots)).items():
                self.e.spot(time.time(), c, p)

        async def lists():
            nonlocal sock
            now = time.time()
            new = self.refresh(now, await asyncio.to_thread(self.web.markets, now))
            if new or sock is None or sock.done():
                if sock:
                    sock.cancel()
                sock = asyncio.create_task(self.stream())
                print(utc(now), len(self.e.M), "markets,", len(self.e.S), "sets", flush=True)

        async def pay():
            ids = self.due(time.time())
            if ids:
                self.pay(time.time(), await asyncio.to_thread(self.web.results, ids))

        async def save():
            self.save()

        async def balance():
            self.balance(time.time())
            self.save()
            print(utc(time.time()), json.dumps(self.stat | {"http": self.web.bytes + web.bytes}), {n: (round(a["cash"], 2), a["n"]) for n, a in self.e.acc.items()}, flush=True)
        await spots()
        tasks = [asyncio.create_task(x) for x in (self.every(3, spots), self.every(300, lists), self.every(120, pay, False), self.every(60, save, False), self.every(600, balance, False))]
        while time.time() < stop:
            await asyncio.sleep(max(.02, 1.02 - time.time() % 1))
            self.second(time.time())
            if max_mb and (self.stat["bytes"] + self.web.bytes + web.bytes) / 1e6 > max_mb:
                print("download limit reached", flush=True)
                break
        for x in [*tasks, *([sock] if sock else [])]:
            x.cancel()
        self.balance(time.time())
        self.save()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["run"])
    ap.add_argument("--hours", type=float, default=5.4)
    ap.add_argument("--out", type=Path, default=Path("paper_sets"))
    ap.add_argument("--max-mb", type=float)
    a = ap.parse_args()
    asyncio.run(Bot(a.out, Web(), time.time()).run(a.hours, a.max_mb))


if __name__ == "__main__":
    main()
