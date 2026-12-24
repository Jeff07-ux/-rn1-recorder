"""Replay one `record-odds` run and quote every recorded live soccer market at the best price.

  python run_sim.py RUN_DIR OUT_DIR [MEMORY]
Output fills.parquet: one row per simulated fill with the mid price 60, 300, 900 and 1800 s later. `queue` is 'back'
(behind all shown size, the honest case) or 'front' (always first, an upper bound).
"""
import bisect
import glob
import gzip
import json
import os
import re
import sys
import time

import duckdb
import pyarrow as pa
import pyarrow.parquet as pq

from maker import simulate

SIZE, LIVE_S = 50, 115 * 60
CASES = (("back", 0.3), ("back", 0.1), ("back", 0.02), ("front", 0.02))        # place in the queue, seconds to send or cancel
run, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
began = time.time()
markets = {}
for p in glob.glob(f"{run}/*/*_markets.jsonl.gz"):
    for line in gzip.open(p, "rt", encoding="utf8"):
        m = json.loads(line)
        if m.get("condition_id") and m.get("game_start") and m.get("tokens"):
            markets[m["condition_id"]] = m
base = lambda m: (re.match(r".*?-\d{4}-\d{2}-\d{2}", m["slug"] or "") or [m["slug"]])[0]
soccer = {base(m) for m in markets.values() if (m["slug"] or "").endswith("-draw")}          # only soccer has a draw market
markets = {c: m for c, m in markets.items() if base(m) in soccer}
ids = {}
for line in open(glob.glob(f"{run}/assets_*.jsonl")[0], encoding="utf8"):
    r = json.loads(line)
    ids[r["token_id"]] = r["tok"]
rows = [(ids[m["tokens"][k]], i, k) for i, m in enumerate(markets.values()) for k in (0, 1) if m["tokens"][k] in ids]
ms = list(markets.values())
db = os.path.join(out, "work.db")
c = duckdb.connect(db)
c.execute("set preserve_insertion_order=false")
if len(sys.argv) > 3:
    c.execute(f"set memory_limit='{sys.argv[3]}'; set threads=2")
c.register("want", pa.table({"tok": pa.array([r[0] for r in rows], pa.int32()), "i": [r[1] for r in rows], "k": [r[2] for r in rows]}))
c.register("gs", pa.table({"i": list(range(len(ms))), "gs": [float(m["game_start"]) for m in ms]}))
# Trades on the second outcome are trades on the first with side and price mirrored. Prices are float32 in the files.
c.execute(f"""create table ev as select i, ts_ms / 1000.0 ts, kind::int kind, (case when k = 1 then 1 - side else side end)::int side,
    round(case when k = 1 then 1 - price::double else price::double end, 4) price, size, round(best_bid::double, 4) bb, round(best_ask::double, 4) ba, k, seq
    from (select distinct * exclude (rt) from read_parquet('{run}/*/*_book_*.parquet')) join want using (tok) join gs using (i)
    where (kind = 2 or k = 0) and ts_ms / 1000.0 between gs - 900 and gs + {LIVE_S} + 2000""")
print("events", c.execute("select kind, k, count(*), count(distinct i) from ev group by 1, 2 order by 1, 2").fetchall())
print("same trade under both outcomes:", c.execute("""select count(*) from ev a join ev b on a.i = b.i and a.ts = b.ts and a.size = b.size and a.price = b.price and a.side = b.side
    where a.kind = 2 and b.kind = 2 and a.k = 0 and b.k = 1""").fetchall())
fills, exposure = [], []
for i in [r[0] for r in c.execute("select i from ev group by 1 having count(*) filter (kind = 0) > 50").fetchall()]:
    ev = c.execute("select ts, kind, side, price, size, bb, ba from ev where i = ? order by ts, seq", [i]).fetchall()
    m, gs = ms[i], float(ms[i]["game_start"])
    mt, mm = [], []
    for e in ev:
        if e[1] == 0 and e[5] is not None and e[5] == e[5] and 0 < e[5] < e[6] < 1:
            mid = (e[5] + e[6]) / 2
            if not mm or mm[-1] != mid:
                mt.append(e[0])
                mm.append(mid)
    if not mt:
        continue
    end = ev[-1][0]
    exposure.append({"slug": m["slug"], "match": base(m), "type": m["sports_market_type"], "seconds": max(0, min(end, gs + LIVE_S) - max(ev[0][0], gs))})
    for queue, latency in CASES:
        for f in simulate(ev, SIZE, latency, gs, gs + LIVE_S, front=queue == "front"):
            row = {"queue": queue, "latency": latency, "match": base(m), "slug": m["slug"], "type": m["sports_market_type"], "game_start": gs, "volume24h": m["volume24h"], **f}
            for h in (1, 10, 60, 300, 900, 1800):
                j = bisect.bisect_right(mt, f["ts"] + h)
                row[f"m{h}"] = mm[j - 1] if j and f["ts"] + h <= end else None
            fills.append(row)
if fills:
    pq.write_table(pa.Table.from_pylist(fills), f"{out}/fills.parquet", compression="zstd")
    pq.write_table(pa.Table.from_pylist(exposure), f"{out}/exposure.parquet", compression="zstd")
c.close()
os.remove(db)
print(f"soccer matches {len(soccer)}, markets {len(exposure)}, fills back {sum(f['queue'] == 'back' for f in fills)}, front {sum(f['queue'] == 'front' for f in fills)}, {time.time() - began:.0f} s")
