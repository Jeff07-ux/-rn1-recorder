"""Resting orders before kick-off on every market of one record-flaznorp run (all sports).

  python -m sim.prematch RUN_DIR OUT_DIR [part/parts]      RUN_DIR: unpacked tars (<day>/<hh>_book.parquet, *_markets.jsonl.gz, assets.jsonl)
Both sides at the best price, 100 ms, from the first complete book to 60 s before kick-off or 30 s before the recording ends.
Writes fills.parquet (one row per simulated fill) and markets.parquet (hours quoted, last quotes, result after closing the rest at bid / ask).
"""
from __future__ import annotations

import glob
import gzip
import json
import sys
import time
from pathlib import Path

import duckdb
import pyarrow as pa
import pyarrow.parquet as pq

from common.config import background
from common.fees import taker_fee
from ingest.events import touch_events

from .maker import simulate
from .replay import marked, mids

# name: order size, latency, position limit, least spread. Fixed on 25 Dec 2026 for the forward test (reports/confirmation_plan.md, step 5)
VARIANTS = {"wide": (200, .1, 1000, .011), "all": (200, .1, 1000, 0.0), "wide 1s": (200, 1.0, 1000, .011), "wide 1000": (1000, .1, 5000, .011)}
STOP, BATCH = 60, 250


def sport_of(m: dict) -> str:
    return next((s for s in ("soccer", "basketball", "tennis", "esports", "hockey") if s in (m.get("tags") or [])), "other")


def closed_out(fills: list[dict], bid: float | None, ask: float | None, rate: float) -> float | None:
    """Dollars after buying and selling as filled and closing the rest at the last quotes, taker fee included."""
    pos = sum(f["size"] * (1 if f["side"] == 0 else -1) for f in fills)
    cash = sum(f["size"] * f["price"] * (-1 if f["side"] == 0 else 1) for f in fills)
    if abs(pos) < 1e-6:
        return cash
    p = bid if pos > 0 else ask
    return None if p is None else cash + pos * p - taker_fee(abs(pos), p, rate)


def markets_of(run: str) -> tuple[list[dict], dict[str, int]]:
    ms, ids = {}, {}
    for p in glob.glob(f"{run}/**/*_markets.jsonl.gz", recursive=True):
        for line in gzip.open(p, "rt", encoding="utf8"):
            m = json.loads(line)
            m = m.get("d", m)
            if m.get("condition_id") and m.get("game_start") and m.get("tokens"):
                ms[m["condition_id"]] = m
    for p in glob.glob(f"{run}/**/assets.jsonl", recursive=True):
        for line in open(p, encoding="utf8"):
            r = json.loads(line)
            ids[r["token"]] = r["id"]
    return [m for m in ms.values() if m["tokens"][0] in ids], ids


def main() -> None:
    background()
    run, out, part = (sys.argv[1:] + ["0/1"])[:3]
    i, n = map(int, part.split("/"))
    c = duckdb.connect()
    c.execute("set threads=1; set memory_limit='600MB'; set enable_progress_bar=false")
    books = f"read_parquet('{run}/**/*_book*.parquet', union_by_name = true, filename = true, file_row_number = true)"
    t0, t1 = c.execute(f"select min(rt), max(rt) from read_parquet('{run}/**/*_book*.parquet', union_by_name = true)").fetchall()[0]
    ms, ids = markets_of(run)
    ms = sorted((m for m in ms if m["game_start"] > t0 + 900), key=lambda m: m["condition_id"])[i::n]
    fills, rows, clock = [], [], time.time()
    for a in range(0, len(ms), BATCH):
        batch = ms[a:a + BATCH]
        w = [(ids[t], j, k, m["game_start"]) for j, m in enumerate(batch) for k, t in enumerate(m["tokens"]) if t in ids]
        c.register("w", pa.table({"tok": pa.array([x[0] for x in w], pa.int32()), "i": [x[1] for x in w], "k": [x[2] for x in w], "gs": [float(x[3]) for x in w]}))
        q = c.execute(f"""select i, rt, ts_ms, kind::int, case when k = 1 then 1 - side else side end, round(case when k = 1 then 1 - price else price end, 4), size
            from {books} join w using (tok) where (kind = 2 or k = 0) and rt < gs order by i, rt, filename, file_row_number""").fetchall()
        lo = 0
        while lo < len(q):
            j, hi = q[lo][0], lo
            while hi < len(q) and q[hi][0] == j:
                hi += 1
            m, ev = batch[j], [(e[0] / 1000, *e[1:]) for e in touch_events([r[1:] for r in q[lo:hi]])]
            lo = hi
            mt, mm = mids(ev)
            if not mt:
                continue
            start, end = mt[0] + 1, min(m["game_start"] - STOP, t1 - 30)
            if end - start < 600:
                continue
            last = next((e for e in reversed(ev) if e[1] == 0 and e[0] <= end + 30 and e[5] and e[6]), (None,) * 7)       # last complete quote; the feeds end with a break
            info = {"slug": m["slug"], "match": str(m.get("game_id") or m["event_slug"]), "sport": sport_of(m), "type": m.get("type")}
            for name, (size, lat, limit, wide) in VARIANTS.items():
                fs = marked(simulate(ev, size, lat, start, end, limit=limit, wide=wide), mt, mm, end + 30, variant=name, game_start=m["game_start"], **info)
                for f in fs:
                    f["mend"] = mm[-1]
                fills += fs
                rows.append({**info, "variant": name, "game_start": m["game_start"], "start": start, "end": end, "hours": (end - start) / 3600, "hours_before": (m["game_start"] - start) / 3600, "fills": len(fs), "shares": sum(f["size"] for f in fs),
                             "pos": sum(f["size"] * (1 if f["side"] == 0 else -1) for f in fs), "bid": last[5], "ask": last[6], "closed": closed_out(fs, last[5], last[6], float(m.get("fee_rate") or 0)),
                             "volume": sum(e[4] for e in ev if e[1] == 2)})
        print(f"{part}: {a + len(batch)}/{len(ms)} markets, {len(fills)} fills, {time.time() - clock:.0f} s", flush=True)
    Path(out).mkdir(parents=True, exist_ok=True)
    for name, x in (("fills", fills), ("markets", rows)):
        if x:
            pq.write_table(pa.Table.from_pylist(x), f"{out}/{name}_{i}.parquet", compression="zstd")


if __name__ == "__main__":
    main()
