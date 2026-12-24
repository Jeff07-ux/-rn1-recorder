"""Every best-price change of every recorded live soccer market, and all public trades, from one `record-odds` run.

  python quotes.py RUN_DIR OUT_DIR      times are exchange milliseconds; prices in terms of the first outcome
"""
import glob
import gzip
import json
import os
import re
import sys

import duckdb
import pyarrow as pa

run, out = sys.argv[1:3]
os.makedirs(out, exist_ok=True)
ms = {}
for p in glob.glob(f"{run}/*/*_markets.jsonl.gz"):
    for line in gzip.open(p, "rt", encoding="utf8"):
        m = json.loads(line)
        if m.get("condition_id") and m.get("game_start") and m.get("tokens"):
            ms[m["condition_id"]] = m
ids = {}
for line in open(glob.glob(f"{run}/assets_*.jsonl")[0], encoding="utf8"):
    r = json.loads(line)
    ids[r["token_id"]] = r["tok"]
base = lambda m: (re.match(r".*?-\d{4}-\d{2}-\d{2}", m["slug"] or "") or [m["slug"] or ""])[0]
draw = {base(m) for m in ms.values() if (m["slug"] or "").endswith("-draw")}
rows = [(ids[t], k, c, m["slug"], base(m), float(m["game_start"])) for c, m in ms.items() if base(m) in draw for k, t in enumerate(m["tokens"]) if t in ids]
cols = list(zip(*rows))
c = duckdb.connect(os.path.join(out, "work.db"))
c.execute("set preserve_insertion_order=false")
c.register("mk0", pa.table({"tok": pa.array(cols[0], pa.int32()), "k": pa.array(cols[1], pa.int32()), "cond": cols[2], "slug": cols[3], "g": cols[4], "gs": cols[5]}))
c.execute("create table mk as select * from mk0")
src = f"(select distinct * exclude (rt) from read_parquet('{run}/*/*_book_*.parquet') semi join mk using (tok))"
c.execute(f"""copy (select slug, g, gs, ts, bid, ask from (select slug, g, gs, ts_ms ts, seq, round(best_bid::double, 4) bid, round(best_ask::double, 4) ask, lag(best_bid) over w pb, lag(best_ask) over w pa
    from {src} join mk using (tok) where kind = 0 and k = 0 and ts_ms / 1000.0 between gs - 1800 and gs + 9000 window w as (partition by slug order by ts_ms, seq))
    where pb is null or abs(pb - bid) > 1e-6 or abs(pa - ask) > 1e-6 order by g, slug, ts, seq) to '{out}/quotes.parquet' (compression zstd, compression_level 12)""")
c.execute(f"""copy (select slug, g, ts_ms ts, (case when k = 1 then 1 - side else side end)::int taker, round(case when k = 1 then 1 - price::double else price::double end, 4) price, size
    from {src} join mk using (tok) where kind = 2 and ts_ms / 1000.0 between gs - 1800 and gs + 9000 order by g, slug, ts) to '{out}/trades.parquet' (compression zstd)""")
print(c.execute(f"select count(*), count(distinct slug), count(distinct g) from '{out}/quotes.parquet'").fetchall())
c.close()
os.remove(os.path.join(out, "work.db"))
