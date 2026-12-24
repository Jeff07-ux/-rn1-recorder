"""Reduce one recording run of `record-odds` to small tables for the Flaznorp study.

  python extract.py RUN_DIR OUT_DIR      RUN_DIR holds assets_*.jsonl and <YYYYMMDD>/<HH>_*
Writes: around.parquet (mid price around each of the wallet's fills), ml_mid.parquet (every mid change of traded
moneyline markets, first outcome), ml_trades.parquet (their public trades), kalshi.parquet.
"""
import glob
import os
import sys

import duckdb

OFFSETS = [-120, -60, -30, -10, -5, -2, -0.3, 1, 3, 10, 30, 60, 180, 300, 900]
run, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
c = duckdb.connect(os.path.join(out, "work.db"))
c.execute("set preserve_insertion_order=false")
if len(sys.argv) > 3:
    c.execute(f"set memory_limit='{sys.argv[3]}'; set threads=2")
c.execute(f"create table fills as select row_number() over (order by ts, token_id, price, size) id, * from '{os.path.dirname(os.path.abspath(__file__))}/fills.parquet'")
c.execute("create table want as select distinct token_id from fills union select distinct token0 from fills where type = 'moneyline'")
a = glob.glob(f"{run}/assets_*.jsonl")[0]
c.execute(f"create table a as select tok, token_id from read_json('{a}', columns={{tok: 'INTEGER', token_id: 'VARCHAR'}}) semi join want using (token_id)")
src = f"read_parquet('{run}/*/*_book_*.parquet')"
c.execute(f"""create table mid as select token_id, ts, bid, ask, (bid + ask) / 2 as mid from (
    select tok, ts_ms / 1000.0 ts, best_bid::double bid, best_ask::double ask, lag(best_bid) over w pb, lag(best_ask) over w pa from {src} semi join a using (tok)
    where kind = 0 and best_bid > 0 and best_ask < 1 and best_ask > best_bid window w as (partition by tok order by ts_ms, seq)) q
    join a on q.tok = a.tok where pb is null or abs(pb - bid) > 1e-6 or abs(pa - ask) > 1e-6""")
c.execute(f"create table lt as select distinct token_id, ts_ms / 1000.0 ts, side, price::double price, size from {src} join a using (tok) where kind = 2")
t0, t1 = c.execute("select min(ts), max(ts) from mid").fetchall()[0]
# Exchange time of a fill: the last public trade with the same token and price near the block time (whole seconds).
c.execute(f"""create table z as select f.id, f.token_id, f.ts, m.mt from fills f semi join mid using (token_id) left join (
    select f.id, max(l.ts) mt from fills f join lt l on l.token_id = f.token_id and abs(l.price - f.price) < 0.0006 and l.ts between f.ts - 8 and f.ts + 1.5
    where f.ts between {t0} and {t1} group by 1) m on m.id = f.id where f.ts between {t0} + 5 and {t1}""")
c.execute(f"create table q as select id, token_id, k, coalesce(mt, ts) + k as at from z, (select unnest({OFFSETS}) k) where coalesce(mt, ts) + k between {t0} and {t1}")
c.execute("create table w as select q.id, q.k, m.mid, m.ask - m.bid spr, q.at - m.ts age from q asof join mid m on q.token_id = m.token_id and q.at >= m.ts")
cols = ", ".join(f"max(mid) filter (k = {k}) as \"m{k}\"" for k in OFFSETS)
c.execute(f"""copy (select z.id, z.mt, w.*, f.* exclude (id) from z join fills f using (id) join (select id as wid, {cols}, max(spr) filter (k = -0.3) spr,
    max(age) filter (k = -0.3) age from w group by 1) w on w.wid = z.id) to '{out}/around.parquet' (compression zstd)""")
ml = "select distinct token0 as token_id from fills where type = 'moneyline'"
c.execute(f"copy (select * from mid semi join ({ml}) using (token_id) order by token_id, ts) to '{out}/ml_mid.parquet' (compression zstd)")
c.execute(f"copy (select * from lt semi join ({ml}) using (token_id) order by token_id, ts) to '{out}/ml_trades.parquet' (compression zstd)")
if glob.glob(f"{run}/*/*_odds_kalshi*.jsonl.gz"):
    c.execute(f"""copy (select t, d->>'ticker' ticker, d->>'event_ticker' ev, d->>'yes_sub_title' yes, (d->>'yes_bid_dollars')::double bid, (d->>'yes_ask_dollars')::double ask,
        (d->>'last_price_dollars')::double last, d->>'occurrence_datetime' occurs, d->>'status' status, d->>'result' result
        from read_json('{run}/*/*_odds_kalshi*.jsonl.gz', format='newline_delimited', columns={{t: 'DOUBLE', k: 'VARCHAR', d: 'JSON'}}) where k = 'market' order by t)
        to '{out}/kalshi.parquet' (compression zstd)""")
print("run", run, "from", t0, "to", t1)
for n in ("mid", "lt", "z", "q"):
    print(n, c.execute(f"select count(*) from {n}").fetchall())
c.close()
os.remove(os.path.join(out, "work.db"))
