"""Network side of the recorder. Every source runs alone; one failing never stops the others."""
from __future__ import annotations

import asyncio
import random
import time
from collections import Counter

import orjson
import websockets

from common.http import DATA, GAMMA, Http, HttpError

from .clock import Gaps
from .universe import parse_events, plan_subscriptions

MARKET_WS = "wss://ws-subscriptions-clob.polymarket.com/ws/market"
SPORTS_WS = "wss://sports-api.polymarket.com/ws"
KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
ESPN = "https://site.api.espn.com/apis/site/v2/sports"
KALSHI_SPORTS = {"Soccer", "Basketball", "Tennis"}
ESPN_LEAGUES = ["soccer/" + x for x in (
    "eng.1 eng.2 eng.3 eng.4 eng.5 eng.fa eng.league_cup sco.1 esp.1 esp.2 esp.copa_del_rey ita.1 ita.2 ita.coppa_italia "
    "ger.1 ger.2 ger.dfb_pokal fra.1 fra.2 fra.coupe_de_france ned.1 por.1 bel.1 tur.1 gre.1 aut.1 den.1 sui.1 nor.1 swe.1 "
    "ksa.1 aus.1 ind.1 tha.1 idn.1 mys.1 sgp.1 jpn.1 chn.1 isr.1 cyp.1 rsa.1 uga.1 ken.1 nga.1 bra.1 arg.1 mex.1 usa.1 col.1 "
    "chi.1 uru.1 per.1 ecu.1 par.1 ven.1 bol.1 crc.1 gua.1 hon.1 slv.1 uefa.champions uefa.europa uefa.europa.conf "
    "caf.nations fifa.friendly club.friendly").split()] + [
    "basketball/nba", "basketball/wnba", "basketball/mens-college-basketball", "basketball/womens-college-basketball",
    "basketball/nbl", "tennis/atp", "tennis/wta"]


# ---------------------------------------------------------------- pure helpers

class FillLog:
    """Returns each fill once. One transaction can hold several identical fills, so copies are counted."""

    def __init__(self, keep: int = 20_000):
        self.seen: dict[tuple, int] = {}
        self.keep = keep

    @staticmethod
    def key(f: dict) -> tuple:
        return f["transaction_hash"], f["token_id"], f["side"], f["size"], f["price"]

    def new(self, rows: list[dict]) -> list[dict]:
        out, page = [], Counter()
        for f in rows:
            k = self.key(f)
            page[k] += 1
            if page[k] > self.seen.get(k, 0):
                self.seen[k] = page[k]
                out.append(f)
        if len(self.seen) > 2 * self.keep:
            for k in list(self.seen)[:self.keep]:
                del self.seen[k]
        return out


def fills_query(name: str, wallet: str, now: float) -> tuple[str, dict]:
    """CloudFront caches /trades for 300 s and /activity for 15 s per URL, so `start` moves with every poll."""
    q = {"user": wallet, "limit": 500, "start": int(now) - 900}
    if name == "taker":
        return DATA + "/trades", {**q, "taker_only": "true"}
    return DATA + "/activity", {**q, "type": "TRADE"}


def sport_series(series: list[dict]) -> list[str]:
    return sorted(s["ticker"] for s in series
                  if s["ticker"].endswith(("GAME", "MATCH")) and KALSHI_SPORTS & set(s.get("tags") or []))


def kalshi_live(events: dict[str, float], now: float) -> list[str]:
    return [e for e, end in events.items() if end - 5 * 3600 <= now <= end + 5400]


def kalshi_query(series: str, now: float) -> dict:
    """Prices are cached for 15 s per URL. A far, moving close-time limit keeps every market and is always fresh."""
    return {"series_ticker": series, "status": "open", "limit": 1000, "max_close_ts": int(now) + 60 * 86400}


def espn_rows(league: str, body: dict) -> list[dict]:
    rows = []
    for ev in body.get("events") or []:
        comps = ev.get("competitions") or [c for g in ev.get("groupings") or [] for c in g.get("competitions") or []]
        for c in comps:
            st = c.get("status") or ev.get("status") or {}
            if (st.get("type") or {}).get("state") not in ("in", "post"):
                continue
            teams = [[t.get("homeAway"), (t.get("team") or t.get("athlete") or {}).get("displayName"),
                      t.get("score") if t.get("score") is not None else [s.get("value") for s in t.get("linescores") or []]]
                     for t in c.get("competitors") or []]
            rows.append({"league": league, "id": c.get("id") or ev.get("id"), "name": ev.get("name"),
                         "date": c.get("date") or ev.get("date"), "state": st["type"]["state"],
                         "detail": st["type"].get("detail"), "clock": st.get("displayClock"), "period": st.get("period"),
                         "teams": teams,
                         "events": [[d.get("clock", {}).get("displayValue"), (d.get("type") or {}).get("text"),
                                     (d.get("team") or {}).get("id")] for d in c.get("details") or []]})
    return rows


# ---------------------------------------------------------------- market books

class Shard:
    def __init__(self, start: float):
        self.tokens: set[str] = set()
        self.queues: list[asyncio.Queue] = []
        self.gaps = Gaps(start)


class MarketFeeds:
    def __init__(self, hub, clock, cap: int, copies: int, log):
        self.hub, self.clock, self.cap, self.copies, self.log = hub, clock, cap, copies, log
        self.shards: list[Shard] = []
        self.tasks: list[asyncio.Task] = []
        self.pairs: dict[str, str] = {}               # first token -> second token
        self.connects = 0

    def set_markets(self, pairs: dict[str, str]) -> None:
        gone = {a: b for a, b in self.pairs.items() if a not in pairs}
        for a, b in gone.items():
            self.hub.stats["missed_dropped"] += self.hub.books[a].missed if a in self.hub.books else 0
            self.hub.drop_market(a, b)
        for a, b in pairs.items():
            self.hub.add_market(a, b)
        self.pairs = dict(pairs)
        dead = set(gone) | set(gone.values())
        for s in self.shards:
            cut = s.tokens & dead
            if cut:
                s.tokens -= cut
                self._send(s, "unsubscribe", cut)
        wanted = [t for p in pairs.items() for t in p]
        for i, add in plan_subscriptions([s.tokens for s in self.shards], wanted, self.cap).items():
            if i == len(self.shards):
                s = Shard(self.clock.now())
                s.tokens = set(add)
                self.shards.append(s)
                for k in range(self.copies):
                    q = asyncio.Queue()
                    s.queues.append(q)
                    self.tasks.append(asyncio.create_task(self._run(s, k, q)))
            else:
                self.shards[i].tokens |= add
                self._send(self.shards[i], "subscribe", add)

    @staticmethod
    def _send(s: Shard, op: str, toks) -> None:
        for q in s.queues:
            q.put_nowait({"assets_ids": list(toks), "operation": op})

    async def _run(self, s: Shard, k: int, q: asyncio.Queue) -> None:
        await asyncio.sleep(k * 1.0)
        fails = 0
        while True:
            try:
                async with websockets.connect(MARKET_WS, max_size=None, ping_interval=None, open_timeout=15,
                                              compression="deflate") as ws:
                    while not q.empty():
                        q.get_nowait()                # the opening frame carries the current token set
                    await ws.send(orjson.dumps({"assets_ids": list(s.tokens), "type": "market"}).decode())
                    self.connects += 1
                    fails = 0
                    out = asyncio.create_task(self._sender(ws, q))
                    try:
                        await self._reader(ws, s, k)
                    finally:
                        out.cancel()
            except (OSError, asyncio.TimeoutError, websockets.WebSocketException) as e:
                self.log("ws_down", {"shard": self.shards.index(s), "feed": k, "err": repr(e)[:200]})
            finally:
                t = self.clock.now()
                s.gaps.down(k, t)
                if not s.gaps.live:
                    self.hub.mark_broken([a for a in s.tokens if a in self.pairs], t)
            fails += 1
            await asyncio.sleep(min(20, 0.3 * 2**fails) * random.uniform(0.7, 1.3))

    async def _sender(self, ws, q: asyncio.Queue) -> None:
        while True:
            try:
                await ws.send(orjson.dumps(await asyncio.wait_for(q.get(), 10)).decode())
            except asyncio.TimeoutError:
                pass
            await ws.send("PING")

    async def _reader(self, ws, s: Shard, k: int) -> None:
        while True:
            raw = await asyncio.wait_for(ws.recv(), 35)       # PONG arrives every 10 s, so silence = dead socket
            rt = self.clock.now()
            s.gaps.up(k, rt)
            if raw == "PONG" or not raw:
                continue
            msg = orjson.loads(raw)
            again: set[str] = set()
            for m in msg if isinstance(msg, list) else (msg,):
                again |= self.hub.on_message(m, rt, k)
            if again:
                self.log("resync", {"feed": k, "tokens": list(again)})
                s.queues[k].put_nowait({"assets_ids": list(again), "operation": "unsubscribe"})
                s.queues[k].put_nowait({"assets_ids": list(again), "operation": "subscribe"})


# ---------------------------------------------------------------- other sources

async def discover(http: Http, tags, now: float, back_h: float, ahead_h: float) -> list[dict]:
    def iso(t):
        return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))
    rows: dict[str, dict] = {}
    for tag in tags:
        q = {"tag_slug": tag, "closed": "false", "limit": 100, "start_time_min": iso(now - back_h * 3600),
             "start_time_max": iso(now + ahead_h * 3600)}
        while True:
            d = await http.get(GAMMA + "/events/keyset", q)
            for r in parse_events(d["events"], now, back_h, ahead_h):
                rows[r["condition_id"]] = r
            if not d.get("next_cursor"):
                break
            q["after_cursor"] = d["next_cursor"]
    return list(rows.values())


async def sports(clock, out, seen_at: dict) -> None:
    async with websockets.connect(SPORTS_WS, max_size=None, ping_interval=None, open_timeout=15) as ws:
        while True:
            m = await asyncio.wait_for(ws.recv(), 30)
            seen_at["sports"] = clock.now()
            if m == "ping":
                await ws.send("pong")
            elif m and m != "pong":
                out.write("sports", clock.now(), orjson.loads(m))


async def fills(http: Http, clock, out, wallet: str, every: float, on_fill, seen_at: dict) -> None:
    logs = {"all": FillLog(), "taker": FillLog()}

    async def poll(name: str, first: bool) -> None:
        (url, q), page = fills_query(name, wallet, clock.now()), []
        for _ in range(10):
            d = await http.get(url, q, tries=3)
            page += d["data"]
            last = d["data"][-1] if d["data"] else None
            cur = d["pagination"].get("next_cursor")
            if not cur or last is None or FillLog.key(last) in logs[name].seen:
                break                                  # overlap with the previous poll: nothing was missed
            q["cursor"] = cur
        else:
            if not first:
                out.write("health", clock.now(), {"k": "fills_overflow", "list": name})
        rt = clock.now()
        for f in reversed(logs[name].new(page)):
            out.write("fills", rt, {"list": name, "ts": f["timestamp"], "token": f["token_id"], "cond": f["condition_id"],
                                    "side": f["side"], "size": f["size"], "price": f["price"], "usdc": f.get("usdc_size"), "slug": f["slug"],
                                    "event": f["event_slug"], "tx": f["transaction_hash"], "backfill": first})
            if name == "all":
                on_fill(f)
        seen_at["fills_" + name] = rt

    first = True
    while True:
        t = time.monotonic()
        await asyncio.gather(poll("all", first), poll("taker", first))
        first = False
        await asyncio.sleep(max(0.05, every - (time.monotonic() - t)))


async def kalshi(http: Http, clock, out, every: float, seen_at: dict) -> None:
    body = await http.get(KALSHI + "/series", {"category": "Sports", "limit": 5000})
    series, events, seen = sport_series(body["series"]), {}, {}
    from datetime import datetime

    async def find() -> None:
        while True:
            for s in series:
                try:
                    d = await http.get(KALSHI + "/events", {"series_ticker": s, "status": "open", "limit": 200,
                                                            "with_nested_markets": "true"}, tries=3)
                except (HttpError, OSError, asyncio.TimeoutError):
                    continue
                for e in d.get("events") or []:
                    occ = next((m["occurrence_datetime"] for m in e.get("markets") or [] if m.get("occurrence_datetime")), None)
                    if occ and e["event_ticker"] not in events:
                        out.write("kalshi_event", clock.now(), {k: e.get(k) for k in (
                            "event_ticker", "series_ticker", "title", "sub_title")} | {"expected_end": occ})
                    if occ:
                        events[e["event_ticker"]] = datetime.fromisoformat(occ.replace("Z", "+00:00")).timestamp()
                await asyncio.sleep(0.35)              # leave most of the request budget to prices
            await asyncio.sleep(600)

    async def price() -> None:
        while True:
            t = time.monotonic()
            live = sorted({e.split("-")[0] for e in kalshi_live(events, clock.now())})
            now_live = set(kalshi_live(events, clock.now()))
            for s in live:
                try:
                    d = await http.get(KALSHI + "/markets", kalshi_query(s, clock.now()), tries=3)
                except (HttpError, OSError, asyncio.TimeoutError) as e:
                    out.write("health", clock.now(), {"k": "kalshi_error", "series": s, "err": repr(e)[:120]})
                    continue
                rt = clock.now()
                for m in d.get("markets") or []:
                    if m["event_ticker"] not in now_live:
                        continue
                    row = [m.get(k) for k in ("yes_bid_dollars", "yes_ask_dollars", "yes_bid_size_fp", "yes_ask_size_fp",
                                              "last_price_dollars", "volume_fp", "status")]
                    if seen.get(m["ticker"]) != row:
                        seen[m["ticker"]] = row
                        out.write("kalshi", rt, [m["ticker"], m.get("yes_sub_title"), *row])
            seen_at["kalshi"] = clock.now()
            await asyncio.sleep(max(0.2, every - (time.monotonic() - t)))

    async with asyncio.TaskGroup() as g:
        g.create_task(find())
        g.create_task(price())


async def espn(http: Http, clock, out, every: float, seen_at: dict) -> None:
    seen: dict[str, bytes] = {}
    bad: set[str] = set()
    active: set[str] = set(ESPN_LEAGUES)
    n = 0
    while True:
        t = time.monotonic()
        full = n % 40 == 0
        for lg in ESPN_LEAGUES if full else sorted(active):
            if lg in bad:
                continue
            try:
                body = await http.get(f"{ESPN}/{lg}/scoreboard", tries=2)
            except HttpError as e:
                if e.status in (400, 404):
                    bad.add(lg)
                continue
            rt, rows = clock.now(), espn_rows(lg, body)
            states = {(((ev.get("status") or {}).get("type")) or {}).get("state") for ev in body.get("events") or []}
            (active.add if "in" in states or "pre" in states or any(r["state"] == "in" for r in rows) else active.discard)(lg)
            for r in rows:
                b = orjson.dumps(r)
                if seen.get(r["id"]) != b:
                    seen[r["id"]] = b
                    out.write("espn", rt, r)
        n += 1
        seen_at["espn"] = clock.now()
        await asyncio.sleep(max(0.5, every - (time.monotonic() - t)))
