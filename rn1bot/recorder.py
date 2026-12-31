"""Order-book recorder (read only; places no orders).

Records, lossless and timestamped on receipt, so later research and the maker-fill
simulator can replay them:

  book       Polymarket CLOB market channel (wss .../ws/market), stored compactly in parquet
             parts (<HH>_book_<n>.parquet, one row per price level event):
               kind 0 = price_change delta, 1 = level of a `book` snapshot, 2 = last trade
               tok  = integer id (data/recorder/assets.jsonl maps it to the token id)
               side 0 = bid / BUY, 1 = ask / SELL; price, size; best_bid, best_ask; seq; ts_ms
             Deltas farther than `window` from the midpoint (best_bid+best_ask)/2 are dropped
             (default 0.10); snapshots keep every level. The raw format repeats long ids in
             every message (about 840 bytes per level change, about 29 GB/day for 150 markets).
             Replay note: a level outside the window may be stale until the next snapshot,
             which the server sends on (re)connect and after trades.
  markets    Gamma metadata of every selected market at each refresh: tokens, game start,
             sportsMarketType, negRisk, rewardsMaxSpread / rewardsMinSize, order minimum, tick.
  rn1        RN1's own fills (Data API /v2/trades) and MERGEs (/v2/activity), polled, so its
             quotes can be compared with the book state at the time.
  odds       Sharp-odds snapshots. Disabled unless an odds source is configured (needs a paid
             key); the stream and hook exist so it can be added without changing the format.
  health     One line a minute: messages, bytes, shards, reconnects, lag.

Other files: data/recorder/<YYYYMMDD>/<HH>_<stream>.jsonl.gz, one JSON object per line with
`rt` = receive time (unix seconds, float). Hourly rotation; each file is a sequence of gzip
members flushed every FLUSH_S seconds, so a crash loses at most that much.

Market selection (refreshed every REFRESH_S): active, not closed sports markets whose game
starts between now - lookback_h and now + horizon_h, ranked by 24h volume, capped at
max_markets, plus the tokens RN1 filled in the last 3 hours (at most 300; added once a
minute in batches). A market stays recorded
after kickoff and after the final whistle until it closes, so the post-whistle window is in
the data.

Disk: about 2.8 MB/min (about 4 GB/day) for 150 top-volume markets at window 0.10, measured
2026-12-17. Size max_markets to the free disk; a VPS is the intended home.

Usage: python -m rn1bot record [--max-markets 150] [--horizon-h 12] [--lookback-h 6] [--hours N]
"""
from __future__ import annotations

import asyncio
import gzip
import itertools
import json
import os
import re
import signal
import threading
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

try:
    import orjson
    _loads = orjson.loads
except ImportError:  # pragma: no cover
    _loads = json.loads
import pyarrow as pa
import pyarrow.parquet as pq

from .chain_rec import ChainCollector
from .finance import HL_COIN, STOCKS, parse_question
from .http import DATA_API, GAMMA_API, Http
from .paths import DATA, STATE, TARGET_WALLET

WS_URL = "wss://ws-subscriptions-clob.polymarket.com/ws/market"
REC_DIR = DATA / "recorder"
SHARD_TOKENS = int(os.getenv("RN1_SHARD_TOKENS", "200"))   # tokens per websocket connection
WS_MAX_QUEUE = int(os.getenv("RN1_WS_MAX_QUEUE", "16"))    # frames buffered before websockets stops reading the socket
PING_S = 10.0               # the market channel expects a text PING about every 10 s
REFRESH_S = 600.0
RN1_POLL_S = 3.0
FLUSH_S = 30.0
STREAMS = ("book", "markets", "rn1", "odds", "health", "spot", "feeds", "chain_fills", "chain_legs")
BOOK_FLUSH_S = 300.0
BOOK_FLUSH_ROWS = 1_000_000
BOOK_COLS = (
    "rt", "ts_ms", "tok", "kind", "side", "price", "size", "best_bid", "best_ask", "seq",
    "recv_ts_ns", "recv_mono_ns", "event_ts_ns", "source_conn_id", "ingest_event_id", "tx_hash",
    "msg_type", "size_before", "delta_size", "book_state_valid", "price_e6",
)


# ---------------------------------------------------------------- storage

class HourlyWriter:
    """Append JSON lines to <root>/<day>/<HH>_<stream>.jsonl.gz, rotating every UTC hour."""

    def __init__(self, root: Path, clock=time.time):
        self.root = root
        self.clock = clock
        self.files: dict[str, tuple[str, gzip.GzipFile]] = {}
        self.counts = {s: 0 for s in STREAMS}
        self.bytes = 0

    def _path(self, stream: str, t: float) -> tuple[str, Path]:
        dt = datetime.fromtimestamp(t, timezone.utc)
        key = dt.strftime("%Y%m%d%H")
        return key, self.root / dt.strftime("%Y%m%d") / f"{dt:%H}_{stream}.jsonl.gz"

    def write(self, stream: str, obj: dict) -> None:
        t = obj.get("rt") or self.clock()
        key, path = self._path(stream, t)
        cur = self.files.get(stream)
        if cur is None or cur[0] != key:
            if cur:
                cur[1].close()
            path.parent.mkdir(parents=True, exist_ok=True)
            self.files[stream] = (key, gzip.open(path, "ab", compresslevel=6))
            cur = self.files[stream]
        line = (json.dumps(obj, separators=(",", ":")) + "\n").encode()
        cur[1].write(line)
        self.counts[stream] += 1
        self.bytes += len(line)

    def flush(self) -> None:
        # close and reopen = a complete gzip member on disk; readers can read up to here
        for stream, (key, f) in list(self.files.items()):
            path = Path(f.name)
            f.close()
            self.files[stream] = (key, gzip.open(path, "ab", compresslevel=6))

    def close(self) -> None:
        for _, f in self.files.values():
            f.close()
        self.files.clear()


class BookWriter:
    """Columnar parquet parts for the order-book stream; flushed every BOOK_FLUSH_S or
    BOOK_FLUSH_ROWS rows, rotating by UTC hour of the first buffered row."""

    def __init__(self, root: Path, window: float = 0.10):
        self.root, self.window = root, window
        self.buf = {c: [] for c in BOOK_COLS}
        self.part = 0
        self.rows = 0
        self.dropped = 0
        self.last_flush = time.time()
        self.assets_path = root / "assets.jsonl"
        self.ids: dict[str, int] = {}
        self.seq: dict[int, int] = {}
        self.depth: dict[int, list[dict[float, float]]] = {}
        self.depth_known: set[int] = set()
        self.run_id = os.environ.get("GITHUB_RUN_ID", "local")
        self.uid_prefix = uuid.uuid4().hex[:12]
        self.count = itertools.count().__next__
        if self.assets_path.exists():
            for line in self.assets_path.read_text(encoding="utf8").splitlines():
                try:
                    a = json.loads(line)
                    self.ids[a["token_id"]] = a["tok"]
                except (ValueError, KeyError):
                    pass

    def tok(self, token_id: str) -> int:
        i = self.ids.get(token_id)
        if i is None:
            i = len(self.ids)
            self.ids[token_id] = i
            self.root.mkdir(parents=True, exist_ok=True)
            with open(self.assets_path, "a", encoding="utf8") as f:
                f.write(json.dumps({"tok": i, "token_id": token_id}) + "\n")
        return i

    def _add(self, rt, ts, tok, kind, side, price, size, bb, ba, seq,
             recv_ts_ns: int, recv_mono_ns: int, source_conn_id: str, msg_type: str,
             size_before: float, delta_size: float, book_state_valid: bool, tx_hash: str = "") -> None:
        b = self.buf
        n = self.count()
        b["rt"].append(rt); b["ts_ms"].append(ts); b["tok"].append(tok); b["kind"].append(kind)  # noqa: E702
        b["side"].append(side); b["price"].append(price); b["size"].append(size)  # noqa: E702
        b["best_bid"].append(bb); b["best_ask"].append(ba); b["seq"].append(seq)  # noqa: E702
        b["recv_ts_ns"].append(recv_ts_ns)
        b["recv_mono_ns"].append(recv_mono_ns)
        b["event_ts_ns"].append(ts * 1_000_000 if ts > 0 else -1)
        b["source_conn_id"].append(source_conn_id)
        b["ingest_event_id"].append(f"{self.run_id}:{self.uid_prefix}:{n}" if kind == 2 else "")
        b["tx_hash"].append(tx_hash)
        b["msg_type"].append(msg_type)
        b["size_before"].append(size_before)
        b["delta_size"].append(delta_size)
        b["book_state_valid"].append(book_state_valid)
        b["price_e6"].append(round(price * 1_000_000) if price == price else -1)
        self.rows += 1

    @staticmethod
    def _f(v):
        try:
            return float(v)
        except (TypeError, ValueError):
            return float("nan")

    @staticmethod
    def _i(v, default=-1):
        try:
            return int(v)
        except (TypeError, ValueError):
            return default

    def add(self, rt: float, x: dict, recv_ts_ns: int | None = None, recv_mono_ns: int | None = None,
            source_conn_id: str = "unknown", msg_type: str | None = None) -> None:
        f, i = self._f, self._i
        recv_ts_ns = int(rt * 1_000_000_000) if recv_ts_ns is None else recv_ts_ns
        recv_mono_ns = -1 if recv_mono_ns is None else recv_mono_ns
        et = x.get("event_type")
        ts = i(x.get("timestamp"))
        if et == "price_change":
            for pc in x.get("price_changes") or []:
                t = self.tok(pc.get("asset_id", ""))
                q = i(pc.get("seq"))
                if q >= 0:
                    old = self.seq.get(t)
                    if old is not None and q > old + 1:
                        self.depth.pop(t, None)
                        self.depth_known.discard(t)
                    self.seq[t] = max(q, old or 0)
                bb, ba, p, sz = f(pc.get("best_bid")), f(pc.get("best_ask")), f(pc.get("price")), f(pc.get("size"))
                side = 0 if pc.get("side") == "BUY" else 1
                if p != p or sz != sz:
                    self.depth.pop(t, None)
                    self.depth_known.discard(t)
                known = t in self.depth_known and p == p and sz == sz
                levels = self.depth.setdefault(t, [{}, {}])
                before = levels[side].get(p, 0.0) if known else float("nan")
                delta = sz - before if known else float("nan")
                if p == p and sz == sz:
                    if sz > 0:
                        levels[side][p] = sz
                    else:
                        levels[side].pop(p, None)
                if self.window and bb == bb and ba == ba and abs(p - (bb + ba) / 2) > self.window:
                    self.dropped += 1
                    continue
                self._add(rt, ts, t, 0, side, p, sz, bb, ba, q,
                          recv_ts_ns, recv_mono_ns, source_conn_id, "DELTA", before, delta, known)
        elif et == "book":
            t = self.tok(x.get("asset_id", ""))
            levels = [{}, {}]
            for side, key in ((0, "bids"), (1, "asks")):
                for lv in x.get(key) or []:
                    p, sz = f(lv.get("price")), f(lv.get("size"))
                    if p == p and sz == sz and sz > 0:
                        levels[side][p] = sz
            self.depth[t] = levels
            self.depth_known.add(t)
            kind_name = msg_type or "SNAPSHOT"
            for side, key in ((0, "bids"), (1, "asks")):
                for lv in x.get(key) or []:
                    self._add(rt, ts, t, 1, side, f(lv.get("price")), f(lv.get("size")), float("nan"), float("nan"), -1,
                              recv_ts_ns, recv_mono_ns, source_conn_id, kind_name, float("nan"), float("nan"), True)
        elif et == "last_trade_price":
            txh = str(x.get("transaction_hash") or x.get("transactionHash") or "")
            self._add(rt, ts, self.tok(x.get("asset_id", "")), 2, 0 if x.get("side") == "BUY" else 1,
                      f(x.get("price")), f(x.get("size")), float("nan"), float("nan"), -1,
                      recv_ts_ns, recv_mono_ns, source_conn_id, "TRADE", float("nan"), float("nan"), False, txh)
        if self.rows - self._flushed_rows() >= BOOK_FLUSH_ROWS or time.time() - self.last_flush >= BOOK_FLUSH_S:
            self.flush()

    def _flushed_rows(self) -> int:
        return self.rows - len(self.buf["rt"])

    def flush(self, wait: bool = False) -> None:
        """Swap the buffer and write it in a background thread (the event loop keeps reading)."""
        self.last_flush = time.time()
        if not self.buf["rt"]:
            if wait and getattr(self, "_thread", None):
                self._thread.join()
            return
        buf, self.buf = self.buf, {c: [] for c in BOOK_COLS}
        prev = getattr(self, "_thread", None)
        if prev:
            prev.join()          # one write at a time keeps part numbers in order
        self._thread = threading.Thread(target=self._write, args=(buf,), daemon=False)
        self._thread.start()
        if wait:
            self._thread.join()

    def _write(self, buf: dict) -> None:
        t0 = buf["rt"][0]
        dt = datetime.fromtimestamp(t0, timezone.utc)
        d = self.root / dt.strftime("%Y%m%d")
        d.mkdir(parents=True, exist_ok=True)
        tbl = pa.table({
            "rt": pa.array(buf["rt"], pa.float64()), "ts_ms": pa.array(buf["ts_ms"], pa.int64()),
            "tok": pa.array(buf["tok"], pa.int32()), "kind": pa.array(buf["kind"], pa.int8()),
            "side": pa.array(buf["side"], pa.int8()), "price": pa.array(buf["price"], pa.float32()),
            "size": pa.array(buf["size"], pa.float64()), "best_bid": pa.array(buf["best_bid"], pa.float32()),
            "best_ask": pa.array(buf["best_ask"], pa.float32()), "seq": pa.array(buf["seq"], pa.int64()),
            "recv_ts_ns": pa.array(buf["recv_ts_ns"], pa.int64()),
            "recv_mono_ns": pa.array(buf["recv_mono_ns"], pa.int64()),
            "event_ts_ns": pa.array(buf["event_ts_ns"], pa.int64()),
            "source_conn_id": pa.array(buf["source_conn_id"], pa.string()),
            "ingest_event_id": pa.array(buf["ingest_event_id"], pa.string()),
            "tx_hash": pa.array(buf["tx_hash"], pa.string()),
            "msg_type": pa.array(buf["msg_type"], pa.string()),
            "size_before": pa.array(buf["size_before"], pa.float64()),
            "delta_size": pa.array(buf["delta_size"], pa.float64()),
            "book_state_valid": pa.array(buf["book_state_valid"], pa.bool_()),
            "price_e6": pa.array(buf["price_e6"], pa.int64()),
        })
        while True:
            path = d / f"{dt:%H}_book_{self.part:05d}.parquet"
            self.part += 1
            if not path.exists():
                break
        tmp = path.with_suffix(".tmp")
        pq.write_table(tbl, tmp, compression="zstd")
        tmp.replace(path)


def read_book(day: str, root: Path = REC_DIR):
    """All book rows of one UTC day as a pyarrow Table (parts concatenated in time order)."""
    parts = sorted((root / day).glob("*_book_*.parquet"))
    return pa.concat_tables([pq.read_table(p) for p in parts]) if parts else None


def iter_stream(day: str, stream: str, root: Path = REC_DIR):
    """Replay helper: yield records of one stream for one UTC day (YYYYMMDD), hour by hour."""
    for p in sorted((root / day).glob(f"*_{stream}.jsonl.gz")):
        with gzip.open(p, "rt", encoding="utf8") as f:
            for line in f:
                try:
                    yield json.loads(line)
                except json.JSONDecodeError:
                    return  # truncated tail of a file still being written


# ---------------------------------------------------------------- market selection

def _jl(v):
    if isinstance(v, str):
        try:
            return json.loads(v)
        except ValueError:
            return None
    return v


def _ts(v) -> float | None:
    if not v:
        return None
    s = str(v).replace(" ", "T").replace("Z", "+00:00")
    if s.endswith("+00"):
        s += ":00"
    try:
        return datetime.fromisoformat(s).timestamp()
    except ValueError:
        return None


def market_row(m: dict) -> dict | None:
    toks = _jl(m.get("clobTokenIds"))
    if not toks or len(toks) != 2:
        return None
    ev = (m.get("events") or [{}])[0]
    return {
        "condition_id": (m.get("conditionId") or "").lower(), "tokens": toks, "question": m.get("question"),
        "slug": m.get("slug"), "event_slug": ev.get("slug"), "series": ev.get("seriesSlug"),
        "sports_market_type": m.get("sportsMarketType"), "game_start": _ts(m.get("gameStartTime")),
        "neg_risk": bool(m.get("negRisk")), "order_min_size": m.get("orderMinSize"),
        "tick": m.get("orderPriceMinTickSize"), "rewards_max_spread": m.get("rewardsMaxSpread"),
        "rewards_min_size": m.get("rewardsMinSize"), "fees_enabled": m.get("feesEnabled"),
        "volume24h": float(m.get("volume24hr") or 0), "best_bid": m.get("bestBid"), "best_ask": m.get("bestAsk"),
    }


def select_markets(http: Http, now: float, horizon_h: float, lookback_h: float, max_markets: int) -> list[dict]:
    """Active sports markets with a game start inside [now - lookback, now + horizon].
    For sports, Gamma's endDate is the scheduled start, so it is used as the server filter."""
    lo = datetime.fromtimestamp(now - lookback_h * 3600, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    hi = datetime.fromtimestamp(now + horizon_h * 3600, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rows, cur = [], None
    for _ in range(400):  # hard stop: 40k markets
        p = {"active": "true", "closed": "false", "limit": 100, "end_date_min": lo, "end_date_max": hi}
        if cur:
            p["after_cursor"] = cur
        body = http.get(GAMMA_API + "/markets/keyset", p, limiter="gamma")
        mk = body.get("markets") or []
        for m in mk:
            if not m.get("sportsMarketType") or not m.get("enableOrderBook", True):
                continue
            r = market_row(m)
            if r and r["game_start"] and now - lookback_h * 3600 <= r["game_start"] <= now + horizon_h * 3600:
                rows.append(r)
        cur = body.get("next_cursor")
        if not mk or not cur or len(mk) < 100:
            break
    rows.sort(key=lambda r: -r["volume24h"])
    return rows[:max_markets]


CLOB_API = "https://clob.polymarket.com"


def select_reward_markets(http: Http, now: float, max_markets: int, pages: int = 3) -> list[dict]:
    """Markets with an active liquidity-reward pool (CLOB /rewards/markets/multi), biggest pool first.
    Used by mode "rewards" to study reward farming; sports games have almost no pools."""
    day = datetime.fromtimestamp(now, timezone.utc).strftime("%Y-%m-%d")
    rows, cur = [], None
    for _ in range(pages):
        p = {"page_size": 500, "order_by": "rate_per_day", "position": "DESC"}
        if cur:
            p["next_cursor"] = cur
        body = http.get(CLOB_API + "/rewards/markets/multi", p, limiter="gamma")
        for m in body.get("data") or []:
            cfg = [c for c in (m.get("rewards_config") or []) if not c.get("end_date") or c["end_date"] >= day]
            rate = sum(float(c.get("rate_per_day") or 0) for c in cfg)
            toks = [t.get("token_id") for t in (m.get("tokens") or [])]
            if rate <= 0 or len(toks) != 2:
                continue
            rows.append({"condition_id": (m.get("condition_id") or "").lower(), "tokens": toks,
                         "question": m.get("question"), "slug": m.get("market_slug"), "event_slug": m.get("event_slug"),
                         "series": None, "sports_market_type": None, "game_start": None,
                         "rewards_max_spread": m.get("rewards_max_spread"), "rewards_min_size": m.get("rewards_min_size"),
                         "rate_per_day": rate, "end_date": m.get("end_date"), "volume24h": float(m.get("volume_24hr") or 0),
                         "spread": m.get("spread")})
        cur = body.get("next_cursor")
        if not cur or cur == "LTE=":
            break
    rows.sort(key=lambda r: -r["rate_per_day"])
    return rows[:max_markets]


# Mode "rewards_tail" (2026-12-18): the pools below the top TAIL_SKIP by rate, at least TAIL_MIN_RATE a day,
# without live-data markets, to test whether quiet long-tail pools pay better per $ than the big ones.
TAIL_SKIP = 300
TAIL_MIN_RATE = 10.0
TAIL_LIVE = re.compile(r"views|temperature|°|tweet|posts|box office|opening weekend|gross|rotten tomatoes|bitcoin|"
                       r"ethereum|solana|\bxrp\b|\bbtc\b|\beth\b|fdv|market cap|price of|close above|close at|stock|"
                       r"s&p|nasdaq|streams|followers|subscribers|rainfall|precipitation|earthquake|fear & greed|"
                       r"mrbeast|say |mention|earnings|home value|cpi|inflation|unemployment|gdp", re.I)


def select_reward_tail(http: Http, now: float, max_markets: int) -> list[dict]:
    rows = select_reward_markets(http, now, 10_000, pages=12)[TAIL_SKIP:]
    rows = [r for r in rows if r["rate_per_day"] >= TAIL_MIN_RATE
            and not TAIL_LIVE.search(f"{r.get('question') or ''} {r.get('event_slug') or ''}")]
    return rows[:max_markets]


# Mode "rewards_small" (2026-12-21): the small pools that the profitable reward farmers quote (median pool rate
# $5-15 a day, data/state/wallets_1221 in the research repo): every live pool paying SMALL_LO to SMALL_HI a day,
# biggest first, live-data markets included (the farmers quote them too; a replay can filter them out).
SMALL_LO = 4.0
SMALL_HI = 20.0


def select_reward_small(http: Http, now: float, max_markets: int) -> list[dict]:
    rows = select_reward_markets(http, now, 20_000, pages=20)
    return [r for r in rows if SMALL_LO <= r["rate_per_day"] <= SMALL_HI][:max_markets]


# Mode "btc" (2026-12-22): the Bitcoin price markets that settle on a price anyone can follow for free, plus Binance's best
# bid / ask (stream `spot`). kind -> how many seconds before its end a market is recorded (well before it starts trading live).
BTC_KINDS = (("5m", r"^btc-updown-5m-", 900), ("15m", r"^btc-updown-15m-", 2700), ("1h", r"^btc-updown-1h-", 9000),
             ("4h", r"^btc-updown-4h-", 21600), ("day_updown", r"^bitcoin-up-or-down-on-", 129600),
             ("above_1h", r"^bitcoin-above-on-.*[ap]m-et$", 9000), ("above_day", r"^bitcoin-above-on-", 129600))
BTC_REFRESH_S = 120.0
SPOT_URL = "wss://data-stream.binance.vision/stream?streams=btcusdt@bookTicker"      # public market-data host, no region block


# Other free Bitcoin prices that may move before Binance spot (stream `feeds`, 2026-12-22): name -> (url, subscribe message).
BTC_FEEDS = {
    "binance_fut": ("wss://fstream.binance.com/stream?streams=btcusdt@bookTicker", None),
    "coinbase": ("wss://ws-feed.exchange.coinbase.com", {"type": "subscribe", "product_ids": ["BTC-USD"], "channels": ["ticker"]}),
    "okx_swap": ("wss://ws.okx.com:8443/ws/v5/public", {"op": "subscribe", "args": [{"channel": "bbo-tbt", "instId": "BTC-USDT-SWAP"}]}),
    "bybit_perp": ("wss://stream.bybit.com/v5/public/linear", {"op": "subscribe", "args": ["orderbook.1.BTCUSDT"]}),
}
FEED_MIN_S = 0.05            # at most one line per feed in this many seconds


def feed_quote(x: dict) -> tuple | None:
    """(bid, bid size, ask, ask size) from a message of any BTC_FEEDS source; a side that did not change is None."""
    d = x.get("data")
    if x.get("type") == "ticker":                                       # Coinbase
        return tuple(float(x[k]) for k in ("best_bid", "best_bid_size", "best_ask", "best_ask_size"))
    if isinstance(d, list) and d and d[0].get("bids") and d[0].get("asks"):       # OKX
        return float(d[0]["bids"][0][0]), float(d[0]["bids"][0][1]), float(d[0]["asks"][0][0]), float(d[0]["asks"][0][1])
    if isinstance(d, dict) and str(x.get("topic", "")).startswith("orderbook"):   # Bybit
        b, a = ([v for v in d.get(k) or [] if float(v[1]) > 0] for k in ("b", "a"))
        return (*(map(float, b[0]) if b else (None, None)), *(map(float, a[0]) if a else (None, None)))
    if isinstance(d, dict) and "B" in d and "A" in d:                   # Binance
        return float(d["b"]), float(d["B"]), float(d["a"]), float(d["A"])
    return None


def select_btc(http: Http, now: float, max_markets: int) -> list[dict]:
    iso = lambda t: datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rows = []
    for lo, hi in ((0, 9000), (9000, 129600)):
        for off in range(0, 400, 100):
            body = http.get(GAMMA_API + "/events", {"tag_slug": "bitcoin", "closed": "false", "limit": 100, "offset": off,
                                                    "order": "endDate", "ascending": "true", "end_date_min": iso(now + lo),
                                                    "end_date_max": iso(now + hi)}, limiter="gamma") or []
            for ev in body:
                slug = str(ev.get("slug"))
                kind = next(((k, w) for k, rx, w in BTC_KINDS if re.search(rx, slug)), None)
                for m in (ev.get("markets") or []) if kind else ():
                    end, toks = _ts(m.get("endDate")), _jl(m.get("clobTokenIds"))
                    if end is None or not now < end < now + kind[1] or len(toks) != 2 or not m.get("acceptingOrders"):
                        continue
                    rows.append({"condition_id": (m.get("conditionId") or "").lower(), "tokens": toks, "kind": kind[0],
                                 "question": m.get("question"), "slug": m.get("slug"), "event_slug": slug, "outcomes": _jl(m.get("outcomes")),
                                 "twap": "TWAP" in str(m.get("description") or ev.get("description") or ""), "end_ts": end,
                                 "rewards_max_spread": m.get("rewardsMaxSpread"), "rewards_min_size": m.get("rewardsMinSize"),
                                 "end_date": m.get("endDate"), "volume24h": float(m.get("volume24hr") or 0),
                                 "tick": m.get("orderPriceMinTickSize"), "min_size": m.get("orderMinSize"),
                                 "fee_schedule": m.get("feeSchedule")})
            if len(body) < 100:
                break
    rows = list({x["condition_id"]: x for x in rows}.values())
    rows.sort(key=lambda x: x["end_ts"])
    return rows[:max_markets]


# Mode "levels" (2026-12-22): every open "what price will Bitcoin / Ethereum / Solana hit" market (day, week, month, year; Solana since the evening of 2026-12-22), Binance best bid / ask of the
# coins (stream `spot`, field `s`), and a full book snapshot of each market every LEVELS_SNAP_S (an hour file must not start with unknown queues).
LEVELS_RX = re.compile(r"^what-price-will-(bitcoin|ethereum|solana)-hit-(on-|in-|before-)?")
LEVELS_Q = re.compile(r"(dip to|reach) \$([\d,]+(?:\.\d+)?)")
LEVELS_KIND = {"on-": "day", None: "week", "in-": "month", "before-": "year"}
LEVELS_SPOT_URL = "wss://data-stream.binance.vision/stream?streams=btcusdt@bookTicker/ethusdt@bookTicker/solusdt@bookTicker"
LEVELS_SNAP_S = 120.0
LEVELS_SPOT_S = 0.2          # at most one spot line per coin in this many seconds


def level_rows(events: list, now: float) -> list[dict]:
    rows = {}
    for ev in events:
        k = LEVELS_RX.search(str(ev.get("slug")))
        for m in (ev.get("markets") or []) if k else ():
            q, end, toks = LEVELS_Q.search(str(m.get("question"))), _ts(m.get("endDate")), _jl(m.get("clobTokenIds"))
            if not q or end is None or end <= now or len(toks) != 2 or m.get("closed") or not m.get("acceptingOrders"):
                continue
            c = (m.get("conditionId") or "").lower()
            rows[c] = {"condition_id": c, "tokens": toks, "kind": LEVELS_KIND[k[2]], "coin": k[1], "side": "low" if q[1] == "dip to" else "high",
                       "level": float(q[2].replace(",", "")), "question": m.get("question"), "slug": m.get("slug"), "event_slug": ev["slug"],
                       "outcomes": _jl(m.get("outcomes")), "end_ts": end, "volume24h": float(m.get("volume24hr") or 0),
                       "tick": m.get("orderPriceMinTickSize"), "min_size": m.get("orderMinSize"), "fee_schedule": m.get("feeSchedule")}
    return list(rows.values())


def select_levels(http: Http, now: float, max_markets: int) -> list[dict]:
    out = []
    for off in range(0, 600, 100):
        body = http.get(GAMMA_API + "/events", {"tag_slug": "hit-price", "closed": "false", "active": "true", "limit": 100, "offset": off},
                        limiter="gamma") or []
        out += body
        if len(body) < 100:
            break
    rows = level_rows(out, now)
    rows.sort(key=lambda x: (x["coin"] == "solana", x["kind"] not in ("month", "year"), -x["volume24h"]))     # Solana never pushes out the other two
    return rows[:max_markets]


def plan_shards(current: list[set[str]], wanted: set[str], size: int = SHARD_TOKENS) -> tuple[list[int], list[set[str]]]:
    """Return (indexes of shards to close, new shards to open). A shard closes only when none
    of its tokens are wanted any more; new tokens go into new shards of at most `size`."""
    close = [i for i, s in enumerate(current) if not (s & wanted)]
    have = set().union(*current) if current else set()
    new = sorted(wanted - have)
    return close, [set(new[i:i + size]) for i in range(0, len(new), size)]


# ---------------------------------------------------------------- recorder

@dataclass
class Stats:
    msgs: int = 0
    reconnects: int = 0
    last_msg_rt: float = 0.0
    lag_sum: float = 0.0
    lag_n: int = 0
    shard_lag: dict = field(default_factory=dict)   # shard label -> [lag sum, n] for the current minute
    rn1_fills: int = 0
    errors: dict = field(default_factory=dict)


# Mode "finance" (2026-12-22): stock, index, metal and energy markets (touches a level, closes above it, up or down on the day), full book snapshots as in
# mode "levels", and the live price of each asset from Hyperliquid: best bid / ask (stream `spot`) and its oracle price (stream `feeds`).
FIN_TAGS = ("stocks", "commodities", "finance")
FIN_WS_URL = "wss://api.hyperliquid.xyz/ws"
FIN_SPOT_S = 0.2


def finance_rows(events: list, now: float) -> list[dict]:
    rows = {}
    for ev in events:
        for m in ev.get("markets") or []:
            p, end, toks = parse_question(m.get("question")), _ts(m.get("endDate")), _jl(m.get("clobTokenIds")) or []
            if p is None or end is None or end <= now or len(toks) != 2 or m.get("closed") or not m.get("acceptingOrders"):
                continue
            c = (m.get("conditionId") or "").lower()
            rows[c] = {"condition_id": c, "tokens": toks, "kind": p[1], "asset": p[0], "level": p[2], "question": m.get("question"), "slug": m.get("slug"),
                       "event_slug": ev.get("slug"), "outcomes": _jl(m.get("outcomes")), "start_date": m.get("startDate"), "end_ts": end,
                       "volume24h": float(m.get("volume24hr") or 0), "tick": m.get("orderPriceMinTickSize"), "min_size": m.get("orderMinSize"),
                       "fee_schedule": m.get("feeSchedule"), "source": m.get("resolutionSource"),
                       "rewards_max_spread": m.get("rewardsMaxSpread"), "rewards_min_size": m.get("rewardsMinSize")}
    return list(rows.values())


def select_finance(http: Http, now: float, max_markets: int) -> list[dict]:
    """Metals, energy, indices and EWY first, then single stocks; in each group the markets that end within 30 hours (new ones have no volume yet), then by volume."""
    iso = datetime.fromtimestamp(now, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = []
    for tag in FIN_TAGS:
        for off in range(0, 1000, 100):
            body = http.get(GAMMA_API + "/events", {"tag_slug": tag, "closed": "false", "active": "true", "limit": 100, "offset": off, "order": "endDate",
                                                    "ascending": "true", "end_date_min": iso}, limiter="gamma") or []
            out += body
            if len(body) < 100:
                break
    rows = finance_rows(out, now)
    rows.sort(key=lambda x: (x["asset"] in STOCKS and x["asset"] != "EWY", x["end_ts"] > now + 108000, -x["volume24h"]))
    return rows[:max_markets]


class Recorder:
    def __init__(self, max_markets: int = 150, horizon_h: float = 12.0, lookback_h: float = 6.0,
                 hours: float | None = None, root: Path = REC_DIR, odds_source=None, window: float = 0.10,
                 mode: str = "sports"):
        self.max_markets, self.horizon_h, self.lookback_h = max_markets, horizon_h, lookback_h
        self.mode = mode
        self.stop_at = time.time() + hours * 3600 if hours else None
        self.w = HourlyWriter(root)
        self.book = BookWriter(root, window)
        self.http = Http(error_log=STATE / "recorder_errors.jsonl")
        self.stats = Stats()
        self.shards: list[set[str]] = []
        self.tasks: list[asyncio.Task] = []
        self.rn1_tokens: dict[str, float] = {}     # token -> last RN1 fill time (receive)
        self.rn1_pending = False
        self.rn1_seen: dict[str, float] = {}
        self.rn1_watermark = time.time() - 120
        self.odds_source = odds_source
        self.stopping = asyncio.Event()
        self.snap_tokens: list[str] = []           # modes "levels" and "finance": first outcome of every recorded market
        self.active_conditions: set[str] = set()
        self.chain = ChainCollector()

    # ------------------------------------------------ websocket shard
    async def _shard(self, tokens: set[str]) -> None:
        import websockets
        backoff, generation = 1.0, 0
        toks = sorted(tokens)
        label = f"{len(toks)}t-{toks[0][-4:] if toks else '0'}"
        while not self.stopping.is_set():
            generation += 1
            source_conn_id = f"{self.book.run_id}:{label}:{generation}"
            try:
                async with websockets.connect(WS_URL, ping_interval=None, max_size=None, open_timeout=20,
                                              max_queue=WS_MAX_QUEUE) as ws:
                    await ws.send(json.dumps({"assets_ids": toks, "type": "market"}))
                    backoff = 1.0
                    last_ping = time.monotonic()
                    while not self.stopping.is_set():
                        try:
                            msg = await asyncio.wait_for(ws.recv(), timeout=PING_S)
                        except asyncio.TimeoutError:
                            msg = None
                        if time.monotonic() - last_ping >= PING_S:
                            await ws.send("PING")
                            last_ping = time.monotonic()
                        if msg is None or msg == "PONG":
                            continue
                        recv_ts_ns = time.time_ns()
                        recv_mono_ns = time.monotonic_ns()
                        rt = recv_ts_ns / 1_000_000_000.0
                        try:
                            data = _loads(msg)
                        except ValueError:
                            self.w.write("health", {"rt": rt, "event": "unparsed", "raw": msg[:500]})
                            continue
                        for x in data if isinstance(data, list) else [data]:
                            if x.get("event_type") == "tick_size_change":
                                self.w.write("markets", {"rt": rt, "event": "tick_size_change", **x})
                            self.book.add(rt, x, recv_ts_ns=recv_ts_ns, recv_mono_ns=recv_mono_ns,
                                          source_conn_id=source_conn_id)
                            self.stats.msgs += 1
                            ts = x.get("timestamp")
                            if ts:
                                try:
                                    lg = rt - int(ts) / 1000.0
                                    self.stats.lag_sum += lg
                                    self.stats.lag_n += 1
                                    sl = self.stats.shard_lag.setdefault(label, [0.0, 0])
                                    sl[0] += lg
                                    sl[1] += 1
                                except (TypeError, ValueError):
                                    pass
                        self.stats.last_msg_rt = rt
            except asyncio.CancelledError:
                return
            except Exception as e:  # noqa: BLE001 - reconnect on any socket failure
                k = type(e).__name__
                self.stats.errors[k] = self.stats.errors.get(k, 0) + 1
                self.stats.reconnects += 1
                self.w.write("health", {"rt": time.time(), "event": "ws_error", "error": str(e)[:300], "tokens": len(toks)})
            await asyncio.sleep(min(backoff, 30))
            backoff *= 2

    def _rn1_wanted(self, now: float, keep_s: float = 3 * 3600, cap: int = 300) -> set[str]:
        """Tokens RN1 filled in the last `keep_s`, most recent first, at most `cap`."""
        recent = sorted(((t, ts) for t, ts in self.rn1_tokens.items() if now - ts <= keep_s), key=lambda x: -x[1])
        self.rn1_tokens = dict(recent)
        return {t for t, _ in recent[:cap]}

    def _reshard(self, wanted: set[str]) -> None:
        close, new = plan_shards(self.shards, wanted)
        for i in sorted(close, reverse=True):
            self.tasks[i].cancel()
            del self.tasks[i]
            del self.shards[i]
        for s in new:
            self.shards.append(s)
            self.tasks.append(asyncio.create_task(self._shard(s)))

    # ------------------------------------------------ periodic jobs
    async def _refresh_loop(self) -> None:
        while not self.stopping.is_set():
            try:
                if self.mode == "rewards":
                    rows = await asyncio.to_thread(select_reward_markets, self.http, time.time(), self.max_markets)
                elif self.mode == "rewards_tail":
                    rows = await asyncio.to_thread(select_reward_tail, self.http, time.time(), self.max_markets)
                elif self.mode == "rewards_small":
                    rows = await asyncio.to_thread(select_reward_small, self.http, time.time(), self.max_markets)
                elif self.mode == "btc":
                    rows = await asyncio.to_thread(select_btc, self.http, time.time(), self.max_markets)
                elif self.mode == "levels":
                    rows = await asyncio.to_thread(select_levels, self.http, time.time(), self.max_markets)
                    self.snap_tokens = [r["tokens"][0] for r in rows]
                elif self.mode == "finance":
                    rows = await asyncio.to_thread(select_finance, self.http, time.time(), self.max_markets)
                    self.snap_tokens = [r["tokens"][0] for r in rows]
                else:
                    rows = await asyncio.to_thread(select_markets, self.http, time.time(), self.horizon_h,
                                                   self.lookback_h, self.max_markets)
                rt = time.time()
                for r in rows:
                    self.w.write("markets", {"rt": rt, **r})
                self.active_conditions = {r["condition_id"].lower() for r in rows if r.get("condition_id")}
                wanted = {t for r in rows for t in r["tokens"]}
                if self.mode == "sports":
                    wanted |= self._rn1_wanted(rt)
                self._reshard(wanted)
                self.w.write("health", {"rt": rt, "event": "refresh", "markets": len(rows),
                                        "tokens": len(wanted), "shards": len(self.shards)})
                print(f"[{_now()}] refresh: {len(rows)} markets, {len(wanted)} tokens, {len(self.shards)} shards", flush=True)
            except Exception as e:  # noqa: BLE001
                self.w.write("health", {"rt": time.time(), "event": "refresh_error", "error": str(e)[:300]})
                print(f"[{_now()}] refresh error: {e}", flush=True)
            await self._sleep(BTC_REFRESH_S if self.mode in ("btc", "levels", "finance") else REFRESH_S)

    def _poll_rn1(self) -> list[dict]:
        # Fixed 15-minute lookback: the Data API can publish fills late and out of order,
        # so a watermark-based start would skip them. Duplicates are removed by key.
        start = int(time.time() - 900)
        out = []
        for path, kind, extra in (("/v2/trades", "TRADE", {"taker_only": "false", "limit": 200}),
                                  ("/v2/activity", "MERGE", {"type": "MERGE", "limit": 100})):
            for page in self.http.paginate(DATA_API + path, {"user": TARGET_WALLET, "start": start, **extra},
                                           "trades" if kind == "TRADE" else "activity", max_pages=5,
                                           stop=lambda pg: bool(pg) and max(r["timestamp"] for r in pg) < start):
                out += [dict(r, _kind=kind) for r in page if r.get("timestamp", 0) >= start]
        return out

    async def _rn1_loop(self) -> None:
        if self.mode in ("btc", "levels", "finance"):
            return
        while not self.stopping.is_set():
            try:
                rows = await asyncio.to_thread(self._poll_rn1)
                rt = time.time()
                new_tokens = set()
                for r in rows:
                    k = "|".join(str(r.get(x)) for x in ("_kind", "transaction_hash", "token_id", "condition_id",
                                                         "side", "size", "price", "timestamp"))
                    if k in self.rn1_seen:
                        continue
                    self.rn1_seen[k] = rt
                    self.w.write("rn1", {"rt": rt, **r})
                    self.stats.rn1_fills += 1
                    if r.get("token_id"):
                        if r["token_id"] not in self.rn1_tokens:
                            new_tokens.add(r["token_id"])
                        self.rn1_tokens[r["token_id"]] = rt
                    self.rn1_watermark = max(self.rn1_watermark, float(r["timestamp"]))
                cutoff = rt - 7200
                self.rn1_seen = {k: v for k, v in self.rn1_seen.items() if v > cutoff}
                if new_tokens:
                    self.rn1_pending = True   # applied once a minute by the health loop (batched shards)
            except Exception as e:  # noqa: BLE001
                self.w.write("health", {"rt": time.time(), "event": "rn1_error", "error": str(e)[:300]})
            await self._sleep(RN1_POLL_S)

    async def _odds_loop(self) -> None:
        if self.odds_source is None:
            self.w.write("health", {"rt": time.time(), "event": "odds_disabled",
                                    "note": "no sharp-odds source configured (needs a paid odds API key)"})
            return
        while not self.stopping.is_set():
            try:
                for snap in await asyncio.to_thread(self.odds_source.fetch):
                    self.w.write("odds", {"rt": time.time(), **snap})
            except Exception as e:  # noqa: BLE001
                self.w.write("health", {"rt": time.time(), "event": "odds_error", "error": str(e)[:300]})
            await self._sleep(getattr(self.odds_source, "interval_s", 30))

    async def _spot_loop(self) -> None:
        """Mode "btc" only: Binance best bid / ask of BTCUSDT, one line per price change."""
        if self.mode != "btc":
            return
        import websockets
        last, last_w, backoff = None, 0.0, 1.0
        while not self.stopping.is_set():
            try:
                async with websockets.connect(SPOT_URL, max_size=2 ** 22) as ws:
                    backoff = 1.0
                    async for raw in ws:
                        rt = time.time()
                        d = _loads(raw).get("data") or {}
                        if "b" not in d or ((d["b"], d["a"]) == last and rt - last_w < 0.1):      # sizes: every 0.1 s
                            continue
                        last, last_w = (d["b"], d["a"]), rt
                        self.w.write("spot", {"rt": round(rt, 3), "b": float(d["b"]), "a": float(d["a"]),
                                              "bq": float(d["B"]), "aq": float(d["A"])})
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001
                self.w.write("health", {"rt": time.time(), "event": "spot_error", "error": str(e)[:200]})
                await self._sleep(backoff)
                backoff = min(backoff * 2, 30)

    async def _levels_spot_loop(self) -> None:
        """Mode "levels" only: Binance best bid / ask of BTCUSDT, ETHUSDT and SOLUSDT."""
        import websockets
        last, last_w, backoff = {}, {}, 1.0
        while not self.stopping.is_set():
            try:
                async with websockets.connect(LEVELS_SPOT_URL, max_size=2 ** 22) as ws:
                    async for raw in ws:
                        rt = time.time()
                        d = _loads(raw).get("data") or {}
                        s = {"BTCUSDT": "bitcoin", "ETHUSDT": "ethereum", "SOLUSDT": "solana"}.get(d.get("s"))
                        if s is None or (d["b"], d["a"]) == last.get(s) or rt - last_w.get(s, 0) < LEVELS_SPOT_S:
                            continue
                        backoff, last[s], last_w[s] = 1.0, (d["b"], d["a"]), rt
                        self.w.write("spot", {"rt": round(rt, 3), "s": s, "b": float(d["b"]), "a": float(d["a"])})
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001
                self.w.write("health", {"rt": time.time(), "event": "spot_error", "error": str(e)[:200]})
            await self._sleep(backoff)
            backoff = min(backoff * 2, 30)

    async def _finance_spot_loop(self) -> None:
        """Mode "finance" only: Hyperliquid best bid / ask and oracle price of every asset in HL_COIN, stamped with our receive time and, for quotes, its own."""
        import websockets
        backoff, last, last_w = 1.0, {}, {}
        while not self.stopping.is_set():
            try:
                async with websockets.connect(FIN_WS_URL, max_size=2 ** 22) as ws:
                    for c in sorted(set(HL_COIN.values())):
                        for kind in ("bbo", "activeAssetCtx"):
                            await ws.send(json.dumps({"method": "subscribe", "subscription": {"type": kind, "coin": f"xyz:{c}"}}))
                    pinged = time.time()
                    while not self.stopping.is_set():
                        raw = await asyncio.wait_for(ws.recv(), 60)      # a silent connection is opened again
                        rt = time.time()
                        if rt - pinged > 30:                             # the server closes a connection that sends nothing for a minute
                            pinged = rt
                            await ws.send('{"method":"ping"}')
                        x = _loads(raw)
                        d, ch = x.get("data") or {}, x.get("channel")
                        if ch not in ("bbo", "activeAssetCtx"):
                            continue
                        s = d["coin"].split(":")[-1]
                        if ch == "bbo":
                            b, a = d["bbo"]
                            if not b or not a:
                                continue
                            v, line = (b["px"], a["px"]), {"s": s, "b": float(b["px"]), "a": float(a["px"]), "ts": d["time"]}
                        else:
                            v = d["ctx"].get("oraclePx")
                            if v is None:
                                continue
                            line = {"s": s, "oracle": float(v)}
                        if v == last.get((ch, s)) or rt - last_w.get((ch, s), 0) < FIN_SPOT_S:
                            continue
                        backoff, last[ch, s], last_w[ch, s] = 1.0, v, rt
                        self.w.write("spot" if ch == "bbo" else "feeds", {"rt": round(rt, 3), **line})
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001
                self.w.write("health", {"rt": time.time(), "event": "spot_error", "error": f"{type(e).__name__} {e}"[:200]})
            await self._sleep(backoff)
            backoff = min(backoff * 2, 30)

    def _fetch_books(self, toks: list[str]) -> list[dict]:
        import requests
        out = []
        for i in range(0, len(toks), 100):
            r = requests.post(CLOB_API + "/books", json=[{"token_id": t} for t in toks[i:i + 100]], timeout=20)
            r.raise_for_status()
            out += r.json()
        return out

    async def _snap_loop(self) -> None:
        """Modes "levels" and "finance": full books over HTTP, stored like the snapshots of the socket (kind 1), stamped with our receive time
        on the exchange's clock: a quiet book carries an old time of its own."""
        while not self.stopping.is_set():
            if self.snap_tokens:
                try:
                    bs = await asyncio.to_thread(self._fetch_books, list(self.snap_tokens))
                    recv_ts_ns = time.time_ns()
                    recv_mono_ns = time.monotonic_ns()
                    rt = recv_ts_ns / 1_000_000_000.0
                    lag = min((v[0] / v[1] for v in self.stats.shard_lag.values() if v[1]), default=0.0)
                    for b in bs:
                        self.book.add(rt, {**b, "event_type": "book", "timestamp": int((rt - lag) * 1000)},
                                      recv_ts_ns=recv_ts_ns, recv_mono_ns=recv_mono_ns,
                                      source_conn_id=f"{self.book.run_id}:rest", msg_type="RESET")
                except Exception as e:  # noqa: BLE001
                    self.w.write("health", {"rt": time.time(), "event": "snap_error", "error": str(e)[:200]})
            await self._sleep(LEVELS_SNAP_S if self.snap_tokens else 2)

    async def _feed_loop(self, name: str, url: str, sub: dict | None) -> None:
        """Mode "btc" only: one of BTC_FEEDS. A feed that is blocked where this runs only leaves a health line."""
        import websockets
        backoff = 1.0
        while not self.stopping.is_set():
            try:
                async with websockets.connect(url, max_size=2 ** 22) as ws:
                    if sub:
                        await ws.send(json.dumps(sub))
                    q, last, last_w = [None] * 4, None, 0.0
                    async for raw in ws:
                        rt = time.time()
                        if rt - last_w < FEED_MIN_S and name == "binance_fut":       # about 900 messages a second
                            continue
                        got = feed_quote(_loads(raw))
                        if got is None:
                            continue
                        backoff = 1.0
                        q = [n if n is not None else o for n, o in zip(got, q)]
                        if None in q or q == last or rt - last_w < FEED_MIN_S:
                            continue
                        last, last_w = q, rt
                        self.w.write("feeds", {"rt": round(rt, 3), "s": name, "b": q[0], "bq": q[1], "a": q[2], "aq": q[3]})
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001
                self.w.write("health", {"rt": time.time(), "event": "feed_error", "feed": name, "error": str(e)[:200]})
            await self._sleep(backoff)
            backoff = min(backoff * 2, 300)

    async def _chain_loop(self) -> None:
        backoff = 10.0
        while not self.stopping.is_set():
            try:
                active_tokens = set().union(*self.shards) if self.shards else set()
                if active_tokens or self.active_conditions:
                    fills, legs = await asyncio.to_thread(self.chain.poll, active_tokens, self.active_conditions)
                    for row in fills:
                        self.w.write("chain_fills", row)
                    for row in legs:
                        self.w.write("chain_legs", row)
                    backoff = 10.0
            except asyncio.CancelledError:
                raise
            except Exception as e:  # noqa: BLE001
                self.w.write("health", {"rt": time.time(), "event": "chain_error", "error": str(e)[:200]})
                backoff = min(backoff * 2, 60.0)
            await self._sleep(backoff)

    async def _health_loop(self) -> None:
        last_msgs, last_bytes, last_rows, last_drop = 0, 0, 0, 0
        while not self.stopping.is_set():
            await self._sleep(60)
            self.w.flush()
            self.book.flush()
            if self.rn1_pending and self.mode == "sports":
                self.rn1_pending = False
                have = set().union(*self.shards) if self.shards else set()
                self._reshard(have | self._rn1_wanted(time.time()))
            s = self.stats
            lag = s.lag_sum / s.lag_n if s.lag_n else None
            rows, drop = self.book.rows - last_rows, self.book.dropped - last_drop
            disk = sum(p.stat().st_size for p in self.book.root.glob("*/*_book_*.parquet"))
            rec = {"rt": time.time(), "event": "minute", "msgs": s.msgs - last_msgs, "book_rows": rows,
                   "dropped_far_levels": drop, "book_disk_mb": round(disk / 1e6, 1), "shards": len(self.shards),
                   "reconnects": s.reconnects, "rn1_fills": s.rn1_fills, "avg_lag_s": lag, "errors": s.errors,
                   "shard_lag_s": {k: round(v[0] / v[1], 2) for k, v in s.shard_lag.items() if v[1]}}
            self.w.write("health", rec)
            print(f"[{_now()}] {rec['msgs']} msg/min, {rows} rows kept, {drop} far levels dropped, "
                  f"book on disk {rec['book_disk_mb']} MB, shards {rec['shards']}, "
                  f"reconnects {s.reconnects}, rn1 fills {s.rn1_fills}, lag {lag if lag is None else round(lag, 2)}s "
                  f"(by shard: {' '.join(f'{v}' for v in rec['shard_lag_s'].values())})", flush=True)
            last_msgs, last_rows, last_drop = s.msgs, self.book.rows, self.book.dropped
            s.lag_sum = s.lag_n = 0
            s.shard_lag = {}
            if self.stop_at and time.time() >= self.stop_at:
                self.stopping.set()

    async def _sleep(self, s: float) -> None:
        try:
            await asyncio.wait_for(self.stopping.wait(), timeout=s)
        except asyncio.TimeoutError:
            pass

    async def run(self) -> None:
        loop = asyncio.get_running_loop()
        for sig in (signal.SIGINT, signal.SIGTERM):
            try:
                loop.add_signal_handler(sig, self.stopping.set)
            except (NotImplementedError, RuntimeError):
                pass  # Windows: KeyboardInterrupt ends asyncio.run instead
        self.w.write("health", {"rt": time.time(), "event": "start", "max_markets": self.max_markets,
                                "horizon_h": self.horizon_h, "lookback_h": self.lookback_h})
        jobs = [asyncio.create_task(j()) for j in (self._refresh_loop, self._rn1_loop, self._odds_loop, self._health_loop, self._spot_loop)]
        if self.mode == "btc":
            jobs += [asyncio.create_task(self._feed_loop(n, *x)) for n, x in BTC_FEEDS.items()]
        if self.mode == "btc" or os.getenv("RN1_CHAIN_REC") == "1":
            jobs.append(asyncio.create_task(self._chain_loop()))
        if self.mode == "levels":
            jobs += [asyncio.create_task(self._levels_spot_loop()), asyncio.create_task(self._snap_loop())]
        if self.mode == "finance":
            jobs += [asyncio.create_task(self._finance_spot_loop()), asyncio.create_task(self._snap_loop())]
        try:
            await self.stopping.wait()
        finally:
            for t in jobs + self.tasks:
                t.cancel()
            await asyncio.gather(*jobs, *self.tasks, return_exceptions=True)
            self.w.write("health", {"rt": time.time(), "event": "stop", "msgs": self.stats.msgs})
            self.book.flush(wait=True)
            self.w.close()
            print(f"[{_now()}] recorder stopped: {self.stats.msgs:,} messages", flush=True)


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%H:%M:%S")


def main(max_markets: int = 150, horizon_h: float = 12.0, lookback_h: float = 6.0, hours: float | None = None,
         window: float = 0.10, mode: str = "sports") -> None:
    rec = Recorder(max_markets, horizon_h, lookback_h, hours, window=window, mode=mode)
    try:
        asyncio.run(rec.run())
    except KeyboardInterrupt:
        rec.book.flush(wait=True)
        rec.w.close()
        print("recorder interrupted", flush=True)
