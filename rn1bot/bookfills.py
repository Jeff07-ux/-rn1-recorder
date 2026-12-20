"""RN1 fills against the recorded order book (the recorder output from `record`).

For every RN1 fill seen in a recording this module rebuilds the order book of the filled token
and of its complement at the moment of the fill and after it, and measures:

  role          maker (price at or below the best bid before the fill), taker (at or above the
                best ask) or inside (between the two; usually a stale or crossed book)
  dist_c        fill price minus best bid before the fill, in cents
  level_size    shares resting at the fill price on the filled token just before the fill
                (RN1's own order plus everyone queued with it)
  pair_sum      fill price + best bid of the complement token before the fill. If RN1 rests at
                the best bid on both tokens this is its pair cost (1 - combined spread).
  spread_c      best ask - best bid of the filled token before the fill
  edge_c        mid before the fill minus the fill price, in cents (half the spread for a maker
                at the best bid)
  mo_<h>        mark-out in cents: mid of the filled token h seconds after the fill minus the
                fill price (positive = the fill was cheap) = edge_c + move_<h>
  move_<h>      mid h seconds after the fill minus mid before it, in cents (adverse selection
                shows up as a negative move after maker fills)
  refill_<h>    shares at the fill price h seconds after the fill, divided by level_size;
                about 1 means the level was refilled (RN1 re-posting or others joining)
  in_game       the fill happened after the market's scheduled game start (None when the market
                was added only because RN1 traded it and has no metadata)

Validity. A fill is used only inside the recording window and when its token's book was already
initialised (a snapshot before the fill). A later book state is used only while the token was
still streaming (it has an event at or after that time) and is not crossed or one-sided.

Fill time. The Data API stamps RN1 fills in whole seconds and about 0.6 s late. Each fill is
matched to the recorder's own trade print: a `last_trade_price` on the same token at the same
price, or on the complement at 1 - price, from 3 s before to 1.5 s after the API time. The
nearest print wins; without one the API time is used (matched = False).

Book rebuild. Events are replayed in server time (ts_ms). A `book` message replaces the whole
book of that token; a `price_change` sets one level (size 0 removes it). Levels farther than the
recorder window (0.10) from the mid are not kept as deltas, so only the top of the book is exact.

Usage: python -m rn1bot bookfills [--dir data/recorder] [--out reports/RECORDER_ANALYSIS.md]
"""
from __future__ import annotations

import bisect
import gzip
import json
import re
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

from .paths import DATA, REPORTS

HORIZONS = (1, 10, 60, 300)          # mark-out horizons in seconds
REFILL = (1, 5)                      # level refill checks in seconds
MATCH_BEFORE_MS, MATCH_AFTER_MS = 3000, 1500
EPS = 1e-6


# ------------------------------------------------------------------ loading
def _jsonl(paths) -> list[dict]:
    out = []
    for p in paths:
        op = gzip.open if str(p).endswith(".gz") else open
        with op(p, "rt", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        out.append(json.loads(line))
                    except ValueError:
                        pass  # a crash can leave half a line at the end of a gzip member
    return out


def _pattern(only: str | None) -> str:
    return f"{only.split('/')[0]}/{only.split('/')[1]}_" if only else "*/*_"


def load_meta(root: Path, only: str | None = None) -> tuple[dict, dict]:
    """Markets of one recording (or one hour of it) without the book: (comp, meta), as in load()."""
    markets = {}
    for m in _jsonl(sorted(Path(root).glob(_pattern(only) + "markets.jsonl.gz"))):
        if m.get("tokens"):
            markets[m["condition_id"]] = m          # latest refresh wins
    comp, meta = {}, {}
    for m in markets.values():
        a, b = m["tokens"]
        comp[a], comp[b] = b, a
        meta[a] = meta[b] = m
    return comp, meta


def _rt_span(files: list[Path]) -> tuple[float, float] | None:
    """Earliest and latest receive time (rt) of the whole book, from the parquet column statistics."""
    lo, hi = float("inf"), float("-inf")
    for f in files:
        md = pq.ParquetFile(f).metadata
        j = md.schema.names.index("rt")
        for i in range(md.num_row_groups):
            s = md.row_group(i).column(j).statistics
            if s is None or not s.has_min_max:
                return None
            lo, hi = min(lo, float(s.min)), max(hi, float(s.max))
    return (lo, hi) if lo <= hi else None


def _cached_book(root: Path, only: str, files: list[Path], want: list) -> tuple[pd.DataFrame, tuple] | None:
    """PAPER_BOOK_CACHE=dir: one parquet per recorded hour, sorted by tok in small row groups, so a read of a
    few tokens skips most of the hour (the recorder files interleave every token, so a filtered read of them
    decodes everything). Rows come back in the original order (column _ord), so a replay is unchanged.
    Built on first use; rebuilt when the hour's source files change (count or total size)."""
    import os
    import pyarrow as pa
    base = os.getenv("PAPER_BOOK_CACHE")
    if not base:
        return None
    sig = f"{len(files)}:{sum(f.stat().st_size for f in files)}"
    out = Path(base) / root.parent.name / f"{only.replace('/', '_')}.parquet"
    ok = False
    if out.exists():
        md = pq.ParquetFile(out).schema_arrow.metadata or {}
        ok = md.get(b"rn1_sig", b"").decode() == sig
    if not ok:
        t = pa.concat_tables([pq.read_table(f) for f in files])
        t = t.append_column("_ord", pa.array(np.arange(t.num_rows, dtype=np.int64)))
        t = t.take(pa.array(np.argsort(t.column("tok").to_numpy(), kind="stable")))   # stable: _ord ascending
        t = t.replace_schema_metadata({**(t.schema.metadata or {}), b"rn1_sig": sig.encode()})
        out.parent.mkdir(parents=True, exist_ok=True)
        tmp = out.with_suffix(".tmp")
        pq.write_table(t, tmp, row_group_size=32768, compression="snappy", use_dictionary=False)  # fastest to write
        tmp.replace(out)
    span = _rt_span([out])
    if want:
        book = pq.read_table(out, filters=[("tok", "in", want)]).to_pandas()
        book = book.sort_values("_ord", kind="stable").drop(columns="_ord").reset_index(drop=True)
    else:
        book = pq.read_schema(files[0]).empty_table().to_pandas()
    return book, span


def load(root: Path, only: str | None = None, book_files: list[Path] | None = None,
         keep_tokens: set | None = None, extras: bool = True, markets: tuple | None = None) -> dict:
    """Read one recording (one recorder run: its token ids are only valid with its assets file).
    only = "YYYYMMDD/HH" restricts the book and markets to one hour.
    book_files, if given, replaces the book file list (markets are then read from every hour).
    keep_tokens: read only these tokens' book rows; rec["rt_span"] then still gives the time span of the whole
    book (from the parquet statistics), so coverage figures do not depend on which tokens were read.
    extras=False skips the RN1 fills and health logs (every hour of the run; the replays do not use them).
    markets: (comp, meta) from load_meta() for the same root and hour, when the caller has read them already."""
    root = Path(root)
    pat = _pattern(only)
    assets = _jsonl(sorted(root.glob("assets*.jsonl")))
    tok2id = {a["tok"]: a["token_id"] for a in assets}
    files = sorted(book_files) if book_files is not None else sorted(root.glob(pat + "book_*.parquet"))
    if not files:
        raise SystemExit(f"no book files under {root}")
    span = None
    cached = None
    if keep_tokens is not None and only and book_files is None:
        cached = _cached_book(root, only, files, [k for k, v in tok2id.items() if v in keep_tokens])
    if cached is not None:
        book, span = cached
    elif keep_tokens is not None:   # read only these tokens' rows (pushes the filter into the parquet reader)
        want = [k for k, v in tok2id.items() if v in keep_tokens]
        if want:
            book = pd.concat([pq.read_table(f, filters=[("tok", "in", want)]).to_pandas() for f in files],
                             ignore_index=True)
        else:
            book = pq.read_schema(files[0]).empty_table().to_pandas()
        span = _rt_span(files)
        if span is None:            # no statistics: read the time column alone
            rt = pd.concat([pq.read_table(f, columns=["rt"]).to_pandas() for f in files]).rt
            span = (float(rt.min()), float(rt.max()))
    else:
        book = pd.concat([pq.read_table(f).to_pandas() for f in files], ignore_index=True)
    book["token_id"] = book["tok"].map(tok2id)
    comp, meta = markets if markets is not None else load_meta(root, only)
    if extras:
        fills = pd.DataFrame([r for r in _jsonl(sorted(root.glob("*/*_rn1.jsonl.gz")))
                              if r.get("token_id") and r.get("price") is not None and r.get("_kind") != "activity"])
        health = _jsonl(sorted(root.glob("*/*_health.jsonl.gz")))
    else:
        fills, health = pd.DataFrame(), []
    return {"book": book, "comp": comp, "meta": meta, "fills": fills, "health": health, "rt_span": span}


def dedupe_fills(f: pd.DataFrame) -> pd.DataFrame:
    """One row per (transaction, token, price, side); the poller can see a fill more than once."""
    if f.empty:
        return f
    f = f[f["side"].str.upper() == "BUY"].copy() if "side" in f else f
    keys = ["transaction_hash", "token_id", "price", "side"]
    f = f.drop_duplicates(keys + ["size"])
    g = f.groupby(keys, as_index=False).agg(size=("size", "sum"), timestamp=("timestamp", "min"),
                                            rt=("rt", "min"), title=("title", "first"), slug=("slug", "first"))
    return g.sort_values("timestamp").reset_index(drop=True)


# ------------------------------------------------------------------ book replay
class Book:
    __slots__ = ("bids", "asks")

    def __init__(self):
        self.bids: dict[float, float] = {}
        self.asks: dict[float, float] = {}

    def state(self, price: float | None = None) -> tuple:
        bb = max(self.bids) if self.bids else np.nan
        ba = min(self.asks) if self.asks else np.nan
        lvl = self.bids.get(round(price, 4), 0.0) if price is not None else np.nan
        return bb, self.bids.get(bb, np.nan), ba, self.asks.get(ba, np.nan), lvl


def replay(ev: pd.DataFrame, queries: list[tuple[int, int, float | None]]) -> dict[int, tuple]:
    """Replay one token's events (sorted by ts_ms) and answer queries (ts_ms, id, price).

    A query at time t sees every event with ts_ms < t (strictly before)."""
    ts = ev["ts_ms"].to_numpy()
    kind = ev["kind"].to_numpy()
    side = ev["side"].to_numpy()
    price = np.round(ev["price"].to_numpy().astype(float), 4)
    size = ev["size"].to_numpy()
    rt = ev["rt"].to_numpy()
    queries = sorted(queries)
    out, b, qi, n = {}, Book(), 0, len(ts)
    snap_key = None
    for i in range(n):
        while qi < len(queries) and queries[qi][0] <= ts[i]:
            q = queries[qi]
            out[q[1]] = b.state(q[2])
            qi += 1
        k = kind[i]
        if k == 1:                                   # level of a full snapshot
            key = (ts[i], rt[i])
            if key != snap_key:
                b.bids.clear()
                b.asks.clear()
                snap_key = key
            (b.bids if side[i] == 0 else b.asks)[price[i]] = size[i]
        elif k == 0:                                 # one level changed
            snap_key = None
            d = b.bids if side[i] == 0 else b.asks
            if size[i] > 0:
                d[price[i]] = size[i]
            else:
                d.pop(price[i], None)
        else:
            snap_key = None
    for q in queries[qi:]:
        out[q[1]] = b.state(q[2])
    return out


# ------------------------------------------------------------------ analysis
def match_times(fills: pd.DataFrame, book: pd.DataFrame, comp: dict) -> pd.DataFrame:
    """Exact fill time from the recorder's trade prints."""
    tr = book[book["kind"] == 2]
    prints = defaultdict(list)
    for tid, t, p in zip(tr["token_id"], tr["ts_ms"], tr["price"]):
        prints[tid].append((int(t), round(float(p), 4)))
    for v in prints.values():
        v.sort()
    t_ms, matched = [], []
    for tid, ts, p in zip(fills["token_id"], fills["timestamp"], fills["price"]):
        api = int(ts) * 1000
        lo, hi = api - MATCH_BEFORE_MS, api + MATCH_AFTER_MS
        best = None
        for tok, want in ((tid, round(p, 4)), (comp.get(tid), round(1 - p, 4))):
            if not tok:
                continue
            arr = prints.get(tok, [])
            j = bisect.bisect_left(arr, (lo, -1.0))
            while j < len(arr) and arr[j][0] <= hi:
                if abs(arr[j][1] - want) < EPS:
                    d = abs(arr[j][0] - (api - 600))
                    if best is None or d < best[0]:
                        best = (d, arr[j][0])
                j += 1
        t_ms.append(best[1] if best else api)
        matched.append(best is not None)
    f = fills.copy()
    f["t_ms"], f["matched"] = t_ms, matched
    return f


def measure(rec: dict) -> pd.DataFrame:
    book, comp, meta = rec["book"], rec["comp"], rec["meta"]
    fills = dedupe_fills(rec["fills"])
    if fills.empty:
        return fills
    have = set(book["token_id"].dropna().unique())
    fills = fills[fills["token_id"].isin(have)].reset_index(drop=True)
    if fills.empty:
        return fills
    rt0, rt1 = book["rt"].min(), book["rt"].max()
    fills = fills[(fills["timestamp"] >= rt0) & (fills["timestamp"] <= rt1)].reset_index(drop=True)
    if fills.empty:
        return fills
    fills = match_times(fills, book, comp)
    snaps = book[book["kind"] == 1].groupby("token_id")["ts_ms"].min()
    last = book.groupby("token_id")["ts_ms"].max()
    fills = fills[fills.apply(lambda r: snaps.get(r.token_id, np.inf) < r.t_ms, axis=1)].reset_index(drop=True)
    if fills.empty:
        return fills
    q = defaultdict(list)                           # token -> [(ts, query id, price)]
    for i, r in fills.iterrows():
        t, tid, p = int(r.t_ms), r.token_id, float(r.price)
        q[tid].append((t, ("pre", i), p))
        for h in HORIZONS:
            q[tid].append((t + h * 1000, (f"h{h}", i), p))
        for h in REFILL:
            q[tid].append((t + h * 1000, (f"r{h}", i), p))
        if comp.get(tid) in have:
            q[comp[tid]].append((t, ("cpre", i), None))
    ans = {}
    ev_by_tok = {k: g.sort_values("ts_ms", kind="stable") for k, g in book.groupby("token_id", sort=False)
                 if k in q}
    for tid, qs in q.items():
        ans.update(replay(ev_by_tok[tid], [(t, (tid, qid), p) for t, qid, p in qs]))
    rows = []
    for i, r in fills.iterrows():
        g = lambda key: ans.get((r.token_id, (key, i)))
        bb, bbs, ba, bas, lvl = g("pre")
        p = float(r.price)
        mid0 = (bb + ba) / 2 if bb < ba else np.nan
        role = "maker" if p <= bb + EPS else ("taker" if p >= ba - EPS else "inside")
        row = {"t_ms": r.t_ms, "matched": r.matched, "token_id": r.token_id, "title": r.title,
               "price": p, "size": r["size"], "usd": p * r["size"], "role": role,
               "best_bid": bb, "best_ask": ba, "spread_c": (ba - bb) * 100 if bb < ba else np.nan,
               "dist_c": (p - bb) * 100, "edge_c": (mid0 - p) * 100,
               "level_size": lvl, "best_bid_size": bbs}
        cp = ans.get((comp.get(r.token_id), ("cpre", i)))
        row["pair_sum"] = p + cp[0] if cp else np.nan
        for h in HORIZONS:
            s = g(f"h{h}")
            ok = bool(s) and r.t_ms + h * 1000 <= last.get(r.token_id, 0) and s[0] < s[2]
            mid = (s[0] + s[2]) / 2 if ok else np.nan
            row[f"mo_{h}"] = (mid - p) * 100
            row[f"move_{h}"] = (mid - mid0) * 100
        for h in REFILL:
            s = g(f"r{h}")
            row[f"refill_{h}"] = s[4] / lvl if s and lvl and lvl > 0 else np.nan
        m = meta.get(r.token_id, {})
        gs = m.get("game_start")
        row["in_game"] = (r.t_ms / 1000 >= gs) if gs else None
        row["market_type"] = m.get("sports_market_type") or "no metadata (RN1-added)"
        row["series"] = m.get("series")
        row["event_slug"] = m.get("event_slug")
        row["rewards_max_spread"] = m.get("rewards_max_spread")
        row["rewards_min_size"] = m.get("rewards_min_size")
        rows.append(row)
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ report
def _q(s: pd.Series, fmt="{:.2f}") -> str:
    s = s.dropna()
    if s.empty:
        return "n/a"
    return (f"median {fmt.format(s.median())}, mean {fmt.format(s.mean())}, "
            f"p10 {fmt.format(s.quantile(.1))}, p90 {fmt.format(s.quantile(.9))} (n={len(s)})")


def _book_stats(book: pd.DataFrame) -> dict:
    return {"t0": book["rt"].min(), "t1": book["rt"].max(), "rows": len(book),
            "tokens": set(book["token_id"].dropna().unique())}


def report(df: pd.DataFrame, rec: dict, root: Path) -> str:
    bs = rec.get("book_stats") or _book_stats(rec["book"])
    t0, t1 = bs["t0"], bs["t1"]
    fmt = lambda t: pd.Timestamp(t, unit="s", tz="UTC").strftime("%Y-%m-%d %H:%M")
    lags = [h["avg_lag_s"] for h in rec["health"] if h.get("event") == "minute" and h.get("avg_lag_s") is not None]
    rec_n = max([h.get("reconnects", 0) for h in rec["health"]] or [0])
    L = [f"# RN1 fills against the recorded order book",
         "",
         f"- **Recording:** `{root}`",
         f"- **Window:** {fmt(t0)} to {fmt(t1)} UTC ({(t1 - t0) / 3600:.2f} h)",
         f"- **Book data:** {bs['rows']:,} rows, {len(bs['tokens'])} tokens",
         f"- **Receive lag:** median {np.median(lags):.2f} s, max {max(lags):.1f} s; reconnects {rec_n}"
         if lags else "- **Receive lag:** n/a",
         ""]
    if df.empty:
        L.append("No RN1 fills on recorded tokens in this window.")
        return "\n".join(L)
    mk = df[df.role == "maker"]
    pct = lambda x: f"{100 * x:.1f}%"
    L += ["## Fills", "",
          f"- **RN1 fills on recorded tokens:** {len(df)} (${df.usd.sum():,.0f}); {pct(df.matched.mean())} matched to a trade print",
          f"- **Role:** maker {pct((df.role == 'maker').mean())}, taker {pct((df.role == 'taker').mean())}, "
          f"inside {pct((df.role == 'inside').mean())}",
          f"- **In-game share (markets with metadata):** {pct(df.in_game.dropna().astype(bool).mean()) if df.in_game.notna().any() else 'n/a'}",
          f"- **Edge at fill vs mid before (c):** {_q(df.edge_c)}",
          "", "## Quote placement (maker fills)", "",
          f"- **Price at the best bid:** {pct((mk.dist_c.abs() < 0.05).mean()) if len(mk) else 'n/a'}",
          f"- **Distance below best bid (c):** {_q(mk.dist_c)}",
          f"- **Spread at fill (c):** {_q(mk.spread_c)}",
          f"- **Shares resting at fill price:** {_q(mk.level_size, '{:,.0f}')}",
          f"- **Fill size (shares):** {_q(df['size'], '{:,.0f}')}",
          f"- **Fill size as share of the level:** {_q((mk['size'] / mk.level_size).replace([np.inf], np.nan))}",
          "", "## Pairs", "",
          f"- **Fill price + best bid of the complement (pair_sum):** {_q(df.pair_sum, '{:.3f}')}",
          f"- **pair_sum below 1:** {pct((df.pair_sum.dropna() < 1 - EPS).mean()) if df.pair_sum.notna().any() else 'n/a'}",
          "", "## Refill of the filled level", ""]
    for h in REFILL:
        L.append(f"- **Shares at the fill price {h} s later / before:** {_q(mk[f'refill_{h}'])}")
    L += ["", "## Mark-outs (cents, mid after h seconds minus fill price)", "",
          "| Group | " + " | ".join(f"{h} s" for h in HORIZONS) + " |",
          "|---|" + "---|" * len(HORIZONS)]
    groups = [("all", df), ("maker", mk), ("taker", df[df.role == "taker"]),
              ("maker in-game", mk[mk.in_game == True]), ("maker pre-game", mk[mk.in_game == False])]  # noqa: E712
    for name, g in groups:
        cells = []
        for h in HORIZONS:
            s = g[f"mo_{h}"].dropna()
            cells.append(f"{s.median():+.2f} / {s.mean():+.2f} (n={len(s)})" if len(s) else "n/a")
        L.append(f"| {name} | " + " | ".join(cells) + " |")
    L += ["", "Cells are median / mean.", "",
          "## Price move after the fill (cents, mid after h seconds minus mid before)", "",
          "| Group | " + " | ".join(f"{h} s" for h in HORIZONS) + " |",
          "|---|" + "---|" * len(HORIZONS)]
    for name, g in groups:
        cells = []
        for h in HORIZONS:
            s = g[f"move_{h}"].dropna()
            cells.append(f"{s.median():+.2f} / {s.mean():+.2f} (n={len(s)})" if len(s) else "n/a")
        L.append(f"| {name} | " + " | ".join(cells) + " |")
    L += ["", "Negative moves after maker fills are adverse selection.", "", "## By market type", "",
          "| Type | Fills | USD | Maker | Median dist (c) | Median spread (c) | Median mo_60 (c) |",
          "|---|---|---|---|---|---|---|"]
    for t, g in df.groupby(df.market_type.fillna("?")):
        L.append(f"| {t} | {len(g)} | {g.usd.sum():,.0f} | {pct((g.role == 'maker').mean())} | "
                 f"{g.dist_c.median():+.2f} | {g.spread_c.median():.2f} | {g.mo_60.median():+.2f} |")
    L += ["", "## Notes", "",
          "- Only the top of the book is exact: deltas more than 0.10 from the mid are not recorded.",
          "- `level_size` includes RN1's own order; RN1's order cannot be told apart from others in "
          "the public book.",
          "- Mark-outs at long horizons are missing for fills close to the end of the recording."]
    return "\n".join(L)


def analyze(root: Path | str = DATA / "recorder", out: Path | str | None = None) -> pd.DataFrame:
    root = Path(root)
    rec = load(root)
    df = measure(rec)
    out = Path(out) if out else REPORTS / "RECORDER_ANALYSIS.md"
    out.write_text(report(df, rec, root), encoding="utf-8")
    if not df.empty:
        df.to_parquet(out.with_suffix(".parquet"), index=False)
    print(f"{len(df)} fills analysed; report {out}")
    return df


HOUR_PREV_FILES = 2    # book files (minutes) of the previous hour loaded to warm up the book
HOUR_NEXT_FILES = 6    # book files of the next hour loaded so 300 s mark-outs near the hour end resolve


def analyze_hourly(root: Path | str, out: Path | str | None = None) -> pd.DataFrame:
    """Like analyze, but one hour at a time, so memory stays near one hour of book data.
    Each pass loads the hour plus a few minutes either side and measures only the fills inside it."""
    import gc
    root = Path(root)
    by_hour: dict[str, list[Path]] = defaultdict(list)
    for f in root.glob("*/*_book_*.parquet"):
        if re.match(r"\d{8}$", f.parent.name):
            by_hour[f"{f.parent.name}/{f.name[:2]}"].append(f)
    keys = sorted(by_hour)
    if not keys:
        raise SystemExit(f"no book files under {root}")
    parts, health, rows, toks, t0, t1 = [], [], 0, set(), np.inf, -np.inf
    for i, key in enumerate(keys):
        files = sorted(by_hour[key])
        if i > 0:
            files = sorted(by_hour[keys[i - 1]])[-HOUR_PREV_FILES:] + files
        if i + 1 < len(keys):
            files += sorted(by_hour[keys[i + 1]])[:HOUR_NEXT_FILES]
        rec = load(root, book_files=files)
        h0 = pd.Timestamp(key.replace("/", " ") + ":00", tz="UTC").timestamp()
        f = rec["fills"]
        if not f.empty:
            rec["fills"] = f[(f["timestamp"] >= h0) & (f["timestamp"] < h0 + 3600)]
        df = measure(rec)
        own = rec["book"][(rec["book"]["rt"] >= h0) & (rec["book"]["rt"] < h0 + 3600)]
        rows += len(own); toks |= set(own["token_id"].dropna().unique())
        if len(own):
            t0, t1 = min(t0, own["rt"].min()), max(t1, own["rt"].max())
        health = rec["health"]
        print(f"bookfills {key}: {len(df)} fills ({len(files)} book files)", flush=True)
        if not df.empty:
            parts.append(df)
        del rec, own, f
        gc.collect()
    df = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()
    summary = {"book_stats": {"t0": t0, "t1": t1, "rows": rows, "tokens": toks}, "health": health}
    out = Path(out) if out else REPORTS / "RECORDER_ANALYSIS.md"
    out.write_text(report(df, summary, root), encoding="utf-8")
    if not df.empty:
        df.to_parquet(out.with_suffix(".parquet"), index=False)
    print(f"{len(df)} fills analysed; report {out}")
    return df


# ------------------------------------------------------------------ fetching hourly recordings
REPO = "Jeff07-ux/-rn1-recorder"
GH_DIR = DATA / "recorder_gh"


def _merge_assets(f: Path, old_lines: list[str]) -> None:
    """Rewrite assets file f as the union of its current lines and old_lines, keyed by tok."""
    rows = {}
    for line in old_lines + (f.read_text().splitlines() if f.exists() else []):
        if line.strip():
            a = json.loads(line)
            prev = rows.get(a["tok"])
            if prev is not None and prev["token_id"] != a["token_id"]:
                raise ValueError(f"{f}: tok {a['tok']} maps to two token ids")
            rows[a["tok"]] = a
    f.write_text("".join(json.dumps(a) + "\n" for a in sorted(rows.values(), key=lambda a: a["tok"])))


def fetch(repo: str = REPO, dest: Path = GH_DIR, prefix: str = "rec") -> list[Path]:
    """Download new hourly tar files from the repo's `rec-*` releases (public, no login) and
    extract each into dest/<run id>/. Returns the run directories that received new hours."""
    import tarfile

    import requests

    dest.mkdir(parents=True, exist_ok=True)
    seen_f = dest / "downloaded.txt"
    seen = set(seen_f.read_text().split()) if seen_f.exists() else set()
    import os
    hdr = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.getenv("GITHUB_TOKEN") else {}
    rels = requests.get(f"https://api.github.com/repos/{repo}/releases", params={"per_page": 50},
                        headers=hdr, timeout=30).json()
    touched = set()
    for rel in rels if isinstance(rels, list) else []:
        if not rel.get("tag_name", "").startswith(f"{prefix}-"):
            continue
        for a in rel.get("assets", []):
            name = a["name"]
            if name in seen or not name.endswith(".tar"):
                continue
            run = name[:-4].split("_")[-1]
            tmp = dest / name
            with requests.get(a["browser_download_url"], stream=True, timeout=120) as r:
                r.raise_for_status()
                with open(tmp, "wb") as f:
                    for chunk in r.iter_content(1 << 20):
                        f.write(chunk)
            # Each hourly tar carries a snapshot of the run's growing assets file. Tars can be
            # extracted out of order (an older hour fetched later), so merge the token maps
            # instead of letting an older snapshot overwrite a newer one.
            before = {f: f.read_text().splitlines() for f in (dest / run).glob("**/assets*.jsonl")}
            with tarfile.open(tmp) as t:
                t.extractall(dest / run, filter="data")
            for f, old in before.items():
                _merge_assets(f, old)
            tmp.unlink()
            seen.add(name)
            seen_f.write_text("\n".join(sorted(seen)))
            touched.add(dest / run)
            print(f"fetched {name} ({a['size'] / 1e6:.1f} MB)")
    return sorted(touched)
