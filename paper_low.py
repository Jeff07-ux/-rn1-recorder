"""Paper test of 1c bids on both sides of new Bitcoin 5-minute Up / Down windows. Reads public data, places no orders, uses no key.

python paper_low.py run --hours H --out DIR      watch every new window, settle finished ones; writes DIR/windows.jsonl

New window: a 24-hours-ahead window appears a few seconds after each 5-minute mark. The bot learns its tokens from the websocket event
`new_market` or from the web API, whichever is first. Our virtual order leaves when the tokens are known and the market accepts orders, and
arrives one measured round trip plus SIGN seconds later. Shares ahead = size of the 1c level at that moment, by the exchange's own clock.
Settlement: 20 minutes after the close, all trades of the window and its result are fetched. Volumes are stored, so any size can be computed later."""
from __future__ import annotations

import argparse
import asyncio
import json
import statistics
import time
from collections import deque
from datetime import datetime
from pathlib import Path

import requests
import websockets

import low_rule as R

GAMMA, CLOB, DATA = "https://gamma-api.polymarket.com", "https://clob.polymarket.com", "https://data-api.polymarket.com"
WS = "wss://ws-subscriptions-clob.polymarket.com/ws/market"
STEP, AHEAD, SIGN, WATCH = 300, 86400, 0.05, 8.0
DELAYS = (0.0, 0.1, 0.25, 0.5, 1.0, 2.0, 4.0)
S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0"


def get(url: str, **p):
    r = S.get(url, params=p, timeout=6)
    return r.json() if r.status_code == 200 else None


def iso(x: str | None) -> float | None:
    return datetime.fromisoformat(x.replace("Z", "+00:00")).timestamp() if x else None


def slug(s: int) -> str:
    return f"btc-updown-5m-{s}"


def tokens(x) -> list | None:
    x = json.loads(x) if isinstance(x, str) else x
    return x if isinstance(x, list) and len(x) == 2 else None


class Store:
    """One JSON line per window; a later line for the same window replaces the earlier one."""

    def __init__(self, d: Path):
        self.f = d / "windows.jsonl"
        self.w = {r["s"]: r for r in map(json.loads, self.f.read_text().splitlines())} if self.f.exists() else {}

    def put(self, r: dict) -> None:
        self.w[r["s"]] = r
        t = self.f.with_suffix(".tmp")
        t.write_text("".join(json.dumps(x, separators=(",", ":")) + "\n" for _, x in sorted(self.w.items())))
        t.replace(self.f)


def rtt() -> tuple[float, float]:
    """Round trip to the order server and its clock minus ours, medians of 7 warm requests. The clock is only good to about half a second
    (whole seconds from the server), so it is stored for information; book messages carry millisecond server times."""
    a = []
    for _ in range(8):
        t = time.time()
        try:
            x = S.get(CLOB + "/time", timeout=5)
            z = time.time()
            a.append((z - t, float(x.text) + 0.5 - (t + z) / 2))
        except (requests.RequestException, ValueError):
            continue
    a = a[1:] or [(9.0, 0.0)]
    return statistics.median(x[0] for x in a), statistics.median(x[1] for x in a)


async def anchor() -> str | None:
    """A token of a running window: the websocket wants at least one."""
    s = int(time.time()) // STEP * STEP + STEP
    m = await asyncio.to_thread(get, GAMMA + "/markets", slug=slug(s))
    t = tokens(m[0]["clobTokenIds"]) if m else None
    return t[0] if t else None


async def find(s: int, until: float) -> dict | None:
    """Tokens from the web API."""
    while time.time() < until:
        try:
            m = await asyncio.to_thread(get, GAMMA + "/markets", slug=slug(s), _=time.time())
        except (requests.RequestException, ValueError):
            m = None
        if m and tokens(m[0].get("clobTokenIds")):
            return dict(t=time.time(), tok=tokens(m[0]["clobTokenIds"]), cond=m[0]["conditionId"], accept=iso(m[0].get("acceptingOrdersTimestamp")))
        await asyncio.sleep(0.15)
    return None


async def listen(s: int, known: asyncio.Future, first: str, until: float) -> None:
    """Tokens from the websocket event."""
    try:
        async with websockets.connect(WS, max_size=None) as w:
            await w.send(json.dumps(dict(type="market", assets_ids=[first], custom_feature_enabled=True)))
            while time.time() < until and not known.done():
                try:
                    x = json.loads(await asyncio.wait_for(w.recv(), 1))
                except (asyncio.TimeoutError, ValueError):
                    continue
                for e in x if isinstance(x, list) else [x]:
                    if e.get("event_type") == "new_market" and e.get("slug") == slug(s):
                        t = tokens(e.get("clob_token_ids") or e.get("assets_ids") or e.get("asset_ids"))
                        if t and not known.done():
                            known.set_result((time.time(), t))
    except (OSError, websockets.WebSocketException):
        return


def note(e: dict, tok: list, q: list) -> float | None:
    """Put one book message into the two queues; returns its server time."""
    k = e.get("event_type")
    if k not in ("book", "price_change") or not e.get("timestamp"):
        return None
    t = float(e["timestamp"]) / 1000
    if k == "book" and e.get("asset_id") in tok:
        q[tok.index(e["asset_id"])].add(t, sum(float(b["size"]) for b in e.get("bids") or [] if abs(float(b["price"]) - R.PRICE) < R.EPS))
    for c in e.get("price_changes") or []:
        if c.get("asset_id") in tok and c.get("side") == "BUY" and abs(float(c["price"]) - R.PRICE) < R.EPS:
            q[tok.index(c["asset_id"])].add(t, float(c["size"]))
    return t


async def book(tok: list, start: float) -> tuple[list, list]:
    """The 1c level of both sides, from the websocket, for WATCH seconds after `start`; plus the delay of the messages."""
    q, lag = [R.Queue(), R.Queue()], []
    while time.time() < start + WATCH:
        try:
            async with websockets.connect(WS, max_size=None) as w:
                await w.send(json.dumps(dict(type="market", assets_ids=tok)))
                while time.time() < start + WATCH:
                    try:
                        x = json.loads(await asyncio.wait_for(w.recv(), 1))
                    except (asyncio.TimeoutError, ValueError):
                        continue
                    for e in x if isinstance(x, list) else [x]:
                        t = note(e, tok, q)
                        if t and e["event_type"] == "price_change":
                            lag.append(time.time() - t)
        except (OSError, websockets.WebSocketException):
            await asyncio.sleep(0.1)
    return q, lag


async def snaps(tok: list, start: float) -> list:
    """Independent look over HTTP: [seconds after start when the answer came, Up size, Down size]."""
    o = []
    while time.time() < start + WATCH:
        try:
            r = await asyncio.to_thread(lambda: S.post(CLOB + "/books", json=[dict(token_id=t) for t in tok], timeout=4).json())
        except (requests.RequestException, ValueError):
            r = None
        if isinstance(r, list):
            b = {x.get("asset_id"): sum(float(y["size"]) for y in x.get("bids") or [] if abs(float(y["price"]) - R.PRICE) < R.EPS) for x in r}
            if all(t in b for t in tok):
                o.append([round(time.time() - start, 3), b[tok[0]], b[tok[1]]])
        await asyncio.sleep(0.25)
    return o


def skew(lag: list, trip: float) -> float:
    """Exchange clock minus our clock: messages should arrive half a round trip after their own time stamp."""
    return trip / 2 - statistics.median(lag) if lag else 0.0


def arrival(q: list, sn: list, send: float, trip: float) -> dict:
    """Shares ahead when our order lands, and for other delays after sending. `send` is in exchange time. Where the book messages do not reach
    back far enough, the first HTTP look taken after that moment is used: an answer shows the book half a round trip before it arrives."""
    def at(d: float):
        v = [x.at(send + d) for x in q]
        if None not in v:
            return [round(x, 2) for x in v], "ws"
        z = [x for x in sn if x[0] - trip / 2 >= d]
        return ([z[0][1], z[0][2]], "http") if z else (None, None)
    a, src = at(trip + SIGN)
    return dict(ahead=a, src=src, delays={str(d): at(d)[0] for d in DELAYS})


async def window(T: int, store: Store) -> None:
    s = T + AHEAD
    if s in store.w:
        return
    trip, clock = await asyncio.to_thread(rtt)
    first = await anchor()
    await asyncio.sleep(max(0.0, T + 3 - time.time()))
    known: asyncio.Future = asyncio.get_running_loop().create_future()
    ear = asyncio.create_task(listen(s, known, first, T + 120)) if first else None
    api = asyncio.create_task(find(s, T + 120))
    done, _ = await asyncio.wait({api, known}, return_when=asyncio.FIRST_COMPLETED)
    m = api.result() if api in done else None
    tok = m["tok"] if m else known.result()[1] if known in done else None
    row = dict(s=s, T=T, trip=round(trip, 4), clock=round(clock, 2))
    if not tok:
        store.put(row | dict(state="missed"))
        return
    t0 = time.time()
    b, h = asyncio.create_task(book(tok, t0)), asyncio.create_task(snaps(tok, t0))
    m = m or await api
    q, lag = await b
    sn = await h
    if m is None:
        store.put(row | dict(state="missed"))
        return
    if m["accept"] and m["accept"] + 1 > t0 and not any(x.h for x in q):       # orders opened late: look again from then
        t0 = max(time.time(), m["accept"])
        (q, lag), sn = await asyncio.gather(book(tok, t0), snaps(tok, t0))
    if ear:
        ear.cancel()
    send = max(t0, m["accept"] or 0.0)
    off = skew(lag, trip)
    a = arrival(q, [[x[0] - (send - t0), x[1], x[2]] for x in sn], send + off, trip)
    k = bool(a["ahead"]) and R.keep(*a["ahead"])
    store.put(row | dict(state="kept" if k else "cancelled" if a["ahead"] else "unknown", cond=m["cond"],
                         seen_ws=round(known.result()[0] - T, 3) if known.done() and not known.cancelled() else None, seen_api=round(m["t"] - T, 3),
                         accept=m["accept"] and round(m["accept"] - T, 3), send=round(send - T, 3),
                         lag=round(statistics.median(lag), 3) if lag else None, skew=round(off, 3), http=sn[:12], **a))
    print(datetime.now().strftime("%H:%M:%S"), slug(s), store.w[s]["state"], a["ahead"], "delays", a["delays"], flush=True)


def settle(r: dict) -> dict | None:
    m = get(GAMMA + "/markets", slug=slug(r["s"]), closed="true")
    if not m:
        return None
    p = [float(x) for x in json.loads(m[0]["outcomePrices"])]
    if sorted(p) != [0.0, 1.0]:
        return None
    o, c = [], None
    for _ in range(60):
        q = dict(limit=1000, taker_only="true", condition=r["cond"])
        d = get(DATA + "/v2/trades", **(q | (dict(cursor=c) if c else {})))
        if d is None:
            return None
        o += [(t["outcome_index"], t["side"] == "BUY", float(t["price"]), float(t["size"])) for t in d["data"]]
        c = d["pagination"].get("next_cursor")
        if not c:
            return dict(up_won=p[0] == 1.0, n=len(o), vol=[[round(x, 2) for x in v] for v in R.volumes(o)])
    return None


async def settler(store: Store, stop: float) -> None:
    """Settles only between 60 and 270 seconds after a 5-minute mark, so it never slows the race."""
    while time.time() < stop:
        for s in sorted(store.w):
            r = store.w[s]
            if r.get("cond") and "vol" not in r and s + STEP + 1200 < time.time():
                while not 60 < time.time() % STEP < 270 and time.time() < stop:
                    await asyncio.sleep(5)
                try:
                    x = await asyncio.to_thread(settle, r)
                except (requests.RequestException, ValueError, KeyError, TypeError) as e:
                    print("settle", s, repr(e)[:120], flush=True)
                    x = None
                if x:
                    store.put(store.w[s] | x)
        await asyncio.sleep(20)


async def run(hours: float, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    store, stop = Store(out), time.time() + hours * 3600
    side = asyncio.create_task(settler(store, stop))
    last = 0
    while True:
        T = (int(time.time()) // STEP + 1) * STEP
        if T == last:
            T += STEP
        if T + 60 > stop:
            break
        last = T
        await asyncio.sleep(max(0.0, T - 12 - time.time()))
        try:
            await window(T, store)
        except Exception as e:                  # one bad window must not stop the test
            print("window", T, repr(e)[:200], flush=True)
            store.put(dict(s=T + AHEAD, T=T, state="error", why=repr(e)[:120]))
    side.cancel()


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("cmd", choices=["run"])
    a.add_argument("--hours", type=float, default=1)
    a.add_argument("--out", type=Path, default=Path("data/paper_low"))
    z = a.parse_args()
    asyncio.run(run(z.hours, z.out))
