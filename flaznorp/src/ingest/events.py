"""Soccer order-book events of one recording run, in one format for both recorders.

  python -m ingest.events RUN_DIR OUT_DIR        RUN_DIR: unpacked tars of record-odds / record, or of record-flaznorp
Writes events.parquet (exchange ms, prices of the first outcome, best bid and ask after each change) and markets.parquet.
"""
from __future__ import annotations

import glob
import gzip
import json
import os
import re
import sys

import duckdb
import pyarrow as pa
import pyarrow.parquet as pq

CHANGE, LEVEL, TRADE, SNAPSHOT, BROKEN = 0, 1, 2, 3, 4


def base(slug: str) -> str:
    return (re.match(r".*?-\d{4}-\d{2}-\d{2}", slug or "") or [slug or ""])[0]


def touch_events(rows: list[tuple]) -> list[tuple]:
    """One market of record-flaznorp, (rt, ts_ms, kind, side, price, size) in order -> (ts, kind, side, price, size, best bid, best ask).
    Snapshots become only the levels that differ; a broken feed is one event without prices."""
    book: tuple[dict, dict] = ({}, {})
    out: list[tuple] = []
    new, new_ts = None, 0

    def put(ts, side, p, s):
        if s > 0:
            book[side][p] = s
        else:
            book[side].pop(p, None)
        out.append((ts, 0, side, p, s, max(book[0], default=None), min(book[1], default=None)))

    def close():
        nonlocal new
        if new is None:
            return
        diff = [(side, p, 0.0) for side in (0, 1) for p in book[side] if p not in new[side]]
        diff += [(side, p, v) for side in (0, 1) for p, v in new[side].items() if book[side].get(p) != v]
        book[0].clear(), book[1].clear()
        book[0].update(new[0]), book[1].update(new[1])
        best = max(book[0], default=None), min(book[1], default=None)
        out.extend((new_ts, 0, side, p, v, *best) for side, p, v in diff)
        new = None

    for rt, ts, kind, side, p, s in rows:
        ts = ts or int(rt * 1000)
        if kind == LEVEL:
            if new is not None:
                new[side][p] = s
            continue
        close()
        if kind == SNAPSHOT:
            new, new_ts = ({}, {}), ts
        elif kind == CHANGE:
            put(ts, side, p, s)
        elif kind == TRADE:
            out.append((ts, 2, side, p, s, None, None))
        else:
            book[0].clear(), book[1].clear()
            out.append((ts, 0, 0, 0.0, 0.0, None, None))
    close()
    return out


def export(c, out: str) -> None:
    """Table ev and out/markets.parquet (row number = i) to events.parquet. A side without orders has no best price."""
    num = lambda x: f"(case when isnan({x}) then null else {x} end)::decimal(6, 4)"
    c.execute(f"""copy (select slug, g, ts, kind::tinyint kind, side::tinyint side, {num('price')} price, size::float size, {num('bb')} bb, {num('ba')} ba, seq
        from ev join (select *, file_row_number i from read_parquet('{out}/markets.parquet', file_row_number = true)) using (i) order by g, slug, ts, seq)
        to '{out}/events.parquet' (compression zstd, compression_level 9)""")


def main() -> None:
    run, out = sys.argv[1:3]
    os.makedirs(out, exist_ok=True)
    ms, ids = {}, {}
    for p in glob.glob(f"{run}/**/*_markets.jsonl.gz", recursive=True):
        for line in gzip.open(p, "rt", encoding="utf8"):
            m = json.loads(line)
            m = m.get("d", m)
            if m.get("condition_id") and m.get("game_start") and m.get("tokens"):
                ms[m["condition_id"]] = m
    for p in glob.glob(f"{run}/**/assets*.jsonl", recursive=True):
        for line in open(p, encoding="utf8"):
            r = json.loads(line)
            ids[r.get("token_id") or r["token"]] = r.get("tok", r.get("id"))
    ours = not any("token_id" in open(p, encoding="utf8").readline() for p in glob.glob(f"{run}/**/assets*.jsonl", recursive=True))
    draw = {base(m["slug"]) for m in ms.values() if (m["slug"] or "").endswith("-draw")}
    ms = [m for m in ms.values() if base(m["slug"]) in draw]
    if not ms:
        print("no soccer")
        return
    pq.write_table(pa.Table.from_pylist([{"slug": m["slug"], "g": base(m["slug"]), "gs": float(m["game_start"])} for m in ms]), f"{out}/markets.parquet")
    rows = [(ids[t], i, k, float(m["game_start"])) for i, m in enumerate(ms) for k, t in enumerate(m["tokens"]) if t in ids]
    c = duckdb.connect(os.path.join(out, "work.db"))
    c.execute("set preserve_insertion_order=false")
    t, i, k, gs = zip(*rows)
    c.register("w0", pa.table({"tok": pa.array(t, pa.int32()), "i": pa.array(i, pa.int32()), "k": pa.array(k, pa.int32()), "gs": gs}))
    c.execute("create table want as select * from w0")
    files = f"read_parquet('{run}/**/*_book*.parquet', union_by_name = true, filename = true)"
    when = "coalesce(nullif(ts_ms, 0) / 1000.0, rt) between gs - 1800 and gs + 9000"
    if not ours:
        c.execute(f"""create table ev as select i, ts_ms ts, kind::int kind, (case when k = 1 then 1 - side else side end)::int side,
            round(case when k = 1 then 1 - price::double else price::double end, 4) price, size::double size, round(best_bid::double, 4) bb, round(best_ask::double, 4) ba, seq
            from (select distinct * exclude (rt, filename) from {files}) join want using (tok) where (kind = 2 or k = 0) and ts_ms / 1000.0 between gs - 1800 and gs + 9000""")
    else:
        c.execute(f"""create table raw as select i, k, rt, ts_ms, kind::int kind, side::int side, round(price, 4) price, size, filename f, file_row_number r
            from read_parquet('{run}/**/*_book*.parquet', union_by_name = true, filename = true, file_row_number = true) join want using (tok) where (kind = 2 or k = 0) and {when}""")
        c.execute("create table ev (i int, ts bigint, kind int, side int, price double, size double, bb double, ba double, seq bigint)")
        q = c.execute("select i, rt, ts_ms, kind, case when k = 1 then 1 - side else side end, round(case when k = 1 then 1 - price else price end, 4), size from raw order by i, rt, f, r").fetchnumpy()
        q = [v.tolist() for v in q.values()]
        cuts = [0] + [n for n in range(1, len(q[0])) if q[0][n] != q[0][n - 1]] + [len(q[0])]
        for a, b in zip(cuts, cuts[1:]):
            e = touch_events(list(zip(*(v[a:b] for v in q[1:])))) if b > a else []
            if e:
                x = list(zip(*e))
                c.register("part", pa.table({"ts": pa.array(x[0], pa.int64()), "kind": x[1], "side": x[2], "price": pa.array(x[3], pa.float64()), "size": pa.array(x[4], pa.float64()),
                                             "bb": pa.array(x[5], pa.float64()), "ba": pa.array(x[6], pa.float64()), "seq": range(len(e))}))
                c.execute(f"insert into ev select {q[0][a]}, ts, kind, side, price, size, bb, ba, seq from part")
    export(c, out)
    print(c.execute(f"select g, count(distinct slug), count(*), count(*) filter (kind = 2), to_timestamp(min(ts) / 1000)::varchar from '{out}/events.parquet' group by 1 order by 1").fetchall())
    c.close()
    os.remove(os.path.join(out, "work.db"))


if __name__ == "__main__":
    main()
