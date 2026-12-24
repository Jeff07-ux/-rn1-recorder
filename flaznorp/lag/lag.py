"""Millisecond study of one `record-odds` run: what happens just before and after the wallet trades, against other traders.

  python lag.py RUN_DIR OUT_DIR FILLS [MEMORY]
All prices are put in terms of the first outcome. Times are the exchange's millisecond stamps.
  trades.parquet   every public trade in matches the wallet trades: whose it was, time since the last events, mid path
  psth.parquet     trades per 50 ms bin around price moves of 1c or more that follow 3 quiet seconds
  quotes.parquet   the wallet's filled resting orders whose placement can be recognised by size: age, time since last move
"""
import glob
import gzip
import json
import os
import re
import sys
import time

import duckdb
import pyarrow as pa

run, out, fills = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
began = time.time()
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
rows = [(i, k, m["tokens"][k], ids[m["tokens"][k]], base(m), m["sports_market_type"] or "", float(m["game_start"]), base(m) in draw)
        for i, m in enumerate(ms.values()) for k in (0, 1) if m["tokens"][k] in ids]
db = os.path.join(out, "work.db")
c = duckdb.connect(db)
c.execute("set preserve_insertion_order=false")
if len(sys.argv) > 4:
    c.execute(f"set memory_limit='{sys.argv[4]}'; set threads=2")
cols = list(zip(*rows))
c.register("mk0", pa.table({"i": pa.array(cols[0], pa.int32()), "k": pa.array(cols[1], pa.int32()), "token_id": cols[2], "tok": pa.array(cols[3], pa.int32()),
                            "g": cols[4], "type": cols[5], "gs": cols[6], "soccer": cols[7]}))
c.execute(f"create table fl0 as select f.*, m.i, m.k, m.g from read_parquet('{fills}') f join mk0 m using (token_id)")
c.execute("create table mk as select * from mk0 semi join fl0 using (g)")
src = f"(select distinct * exclude (rt) from read_parquet('{run}/*/*_book_*.parquet') semi join mk using (tok))"
c.execute(f"""create table q as select i, ts, bid, ask, (bid + ask) / 2 as mid, (bid + ask) / 2 - lag((bid + ask) / 2) over (partition by i order by ts, seq) as d from (
    select i, ts_ms ts, seq, round(best_bid::double, 4) bid, round(best_ask::double, 4) ask, lag(best_bid) over w pb, lag(best_ask) over w pa
    from {src} join mk using (tok) where kind = 0 and k = 0 and best_bid > 0 and best_ask < 1 and best_ask > best_bid window w as (partition by i order by ts_ms, seq))
    where pb is null or abs(pb - bid) > 1e-6 or abs(pa - ask) > 1e-6""")
c.execute("create table q1 as select i, ts, arg_max(bid, mid) bid, arg_max(ask, mid) ask, any_value(mid) mid, sum(d) d from q group by i, ts")
c.execute(f"""create table t as select row_number() over (order by ts, i) id, i, g, ts, taker, price, size from (select i, g, ts_ms ts,
    (case when k = 1 then 1 - side else side end)::int taker, round(case when k = 1 then 1 - price::double else price::double end, 4) price, size from {src} join mk using (tok) where kind = 2)""")
# Which public trade is his? Same market, price and direction, block time close, exact size first.
c.execute("""create table f as select row_number() over (order by ts, token_id, price, size) fid, i, g, ts, role, size, price own, sum_size, case when k = 0 then price else 1 - price end p0, k from (
    select ts, token_id, price, role, i, k, g, sum(size) size, sum(size) sum_size from fl0 group by all)""")
c.execute("""create table match as select fid, id, role from (select f.fid, t.id, f.role, row_number() over (partition by f.fid order by (abs(t.size - f.size) < .02) desc, abs(f.ts - t.ts / 1000.0 - .4)) n
    from f join t on t.i = f.i and abs(t.price - f.p0) < .0006 and t.taker = (case when f.role = 'taker' then f.k else 1 - f.k end)
    and t.ts / 1000.0 between f.ts - 6 and f.ts + 1.5 and t.size > f.size - .02) where n = 1""")
c.execute("""create table t2 as select t.*, coalesce(m.taker, false) his_taker, coalesce(m.maker, false) his_maker from t
    left join (select id, bool_or(role = 'taker') taker, bool_or(role = 'maker') maker from match group by 1) m using (id)""")
OFF = [-5000, -3000, -2000, -1500, -1250, -1000, -750, -500, -250, -100, -50, -1, 0, 50, 100, 250, 500, 1000, 2000, 5000, 10000]
c.execute(f"create table o as select id, k, w.mid from (select id, i, x.k, ts + x.k a from t2, (select unnest({OFF}) k) x) z asof join q1 w on w.i = z.i and w.ts <= z.a")
piv = ", ".join(f"max(mid) filter (k = {k}) as \"m{k}\"" for k in OFF)
c.execute(f"""copy (select t2.*, mk.type, mk.gs, mk.soccer, a.ts qts, a.bid, a.ask, a.d last_move, b.ts big_ts, b.d big_d, e.ts prev_trade, e.taker prev_taker, h.ts other_ts, h.i other_i, o.* exclude (id)
    from t2 join (select distinct i, type, gs, soccer from mk where k = 0) mk using (i)
    asof left join (select * from q1) a on a.i = t2.i and a.ts < t2.ts
    asof left join (select * from q1 where abs(d) >= .0099) b on b.i = t2.i and b.ts < t2.ts
    asof left join (select i, ts, any_value(taker) taker from t group by 1, 2) e on e.i = t2.i and e.ts < t2.ts
    asof left join (select g, ts, min(i) i from (select mk.g, q1.i, q1.ts from q1 join (select distinct i, g from mk) mk using (i) where abs(d) >= .0099) group by 1, 2 having count(*) >= 1) h on h.g = t2.g and h.ts < t2.ts
    join (select id, {piv} from o group by 1) o on o.id = t2.id) to '{out}/trades.parquet' (compression zstd)""")
# Trades around price moves: a move of 1c or more after 3 s without any such move in the match.
c.execute("""create table mv as select * from (select q1.i, mk.g, mk.soccer, q1.ts, q1.d, q1.ts - lag(q1.ts) over (partition by mk.g order by q1.ts) gap
    from q1 join (select distinct i, g, soccer, gs from mk) mk using (i) where abs(d) >= .0099 and q1.ts / 1000.0 >= mk.gs) where gap > 3000""")
c.execute(f"""copy (select mv.soccer, t2.i = mv.i same_market, (t2.taker = 0) = (mv.d > 0) along, his_taker, his_maker, floor((t2.ts - mv.ts) / 50)::int bin, count(*) n, sum(size * price) usd
    from mv join t2 on t2.g = mv.g and t2.ts between mv.ts - 3000 and mv.ts + 6000 group by all) to '{out}/psth.parquet' (compression zstd)""")
c.execute(f"copy (select soccer, count(*) moves from mv group by 1) to '{out}/moves.parquet'")
# His resting orders: the book level grew by exactly the size later filled (multiples of 5 are left out, too many people use them).
c.execute(f"""create table inc as select tok, side, price, ts, size - prev d from (select tok, side, round(price::double, 4) price, ts_ms ts, size,
    coalesce(lag(size) over (partition by tok, side, price order by ts_ms, seq), 0) prev from {src} where kind = 0) where size > prev""")
c.execute(f"""copy (select x.*, a.ts move_ts, a.d move, (x.k = 0) up, z.ts other_ts from (select f.fid, f.i, f.g, f.k, f.own, f.size, t.ts hit, max(inc.ts) placed, count(*) candidates
    from f join match m on m.fid = f.fid and m.role = 'maker' join t on t.id = m.id join mk on mk.i = f.i and mk.k = f.k
    join inc on inc.tok = mk.tok and inc.side = 0 and abs(inc.price - f.own) < .0006 and abs(inc.d - f.size) < .006 and inc.ts <= t.ts and inc.ts > t.ts - 3600000
    where abs(f.size / 5 - round(f.size / 5)) > .002 and f.size > 5 group by all) x
    asof left join (select * from q1) a on a.i = x.i and a.ts < x.placed
    asof left join (select mk.g, q1.ts, any_value(q1.i) i from q1 join (select distinct i, g from mk) mk using (i) group by 1, 2) z on z.g = x.g and z.ts < x.placed) to '{out}/quotes.parquet' (compression zstd)""")
# Fine timing: 10 ms bins after the same moves. Resting orders have no matching delay, so they show the reaction itself.
c.execute(f"create table hq as select *, hit - placed age from read_parquet('{out}/quotes.parquet') where candidates = 1")
c.execute("create table own as select distinct i, ts from t2 where his_taker")
c.execute("create table mv2 as select mv.*, exists (select 1 from own where own.i = mv.i and own.ts between mv.ts - 5 and mv.ts + 5) mine from mv")
c.execute(f"""copy (select mv.soccer, mv.mine, t2.i = mv.i same_market, (t2.taker = 0) = (mv.d > 0) along, his_taker his, 'taker' what, (floor((t2.ts - mv.ts) / 10) * 10)::int ms, count(*) n
    from mv2 mv join t2 on t2.g = mv.g and t2.ts between mv.ts - 500 and mv.ts + 2499 group by all
    union all select mv.soccer, mv.mine, h.i = mv.i, (h.k = 0) = (mv.d > 0), true, 'placed', (floor((h.placed - mv.ts) / 10) * 10)::int, count(*)
    from mv2 mv join hq h on h.g = mv.g and h.placed between mv.ts - 500 and mv.ts + 2499 group by all
    union all select mv.soccer, mv.mine, x.i = mv.i, (x.side = 0) = (mv.d > 0), false, 'placed', (floor((x.ts - mv.ts) / 10) * 10)::int, count(*)
    from mv2 mv join (select mk.i, mk.g, inc.side, inc.ts from inc join mk using (tok) where mk.k = 0) x on x.g = mv.g and x.ts between mv.ts - 500 and mv.ts + 2499 group by all) to '{out}/fine.parquet' (compression zstd)""")
c.execute(f"copy (select soccer, mine, count(*) moves from mv2 group by all) to '{out}/moves2.parquet'")
# Ordinary placements in the same markets, as the yardstick for "placed so soon after the last quote change".
c.execute(f"""copy (select x.*, a.ts move_ts, z.ts other_ts from (select mk.i, mk.g, inc.ts placed from inc join mk using (tok) semi join hq on hq.i = mk.i where mk.k = 0 using sample 20000 rows) x
    asof left join q1 a on a.i = x.i and a.ts < x.placed
    asof left join (select mk.g, q1.ts, any_value(q1.i) i from q1 join (select distinct i, g from mk) mk using (i) group by 1, 2) z on z.g = x.g and z.ts < x.placed) to '{out}/placements_all.parquet' (compression zstd)""")
# Share of trades that are fast reactions: is there an event in the match 1,000-1,040 ms earlier, against windows beside it?
c.execute("""create table tt as select t2.id, t2.i, t2.g, t2.ts, t2.taker, t2.price, t2.size, t2.his_taker his, mk.soccer, mk.type from t2 join (select distinct i, gs, soccer, type from mk where k = 0) mk using (i)
    where t2.ts / 1000.0 >= mk.gs and (t2.his_taker or hash(t2.id) % 5 = 0)""")
c.execute("""create table evs as select i, g, ts, 'quote' what from (select q1.i, mk.g, q1.ts from q1 join (select distinct i, g from mk) mk using (i))
    union all select q1.i, mk.g, q1.ts, 'move1c' from q1 join (select distinct i, g from mk) mk using (i) where abs(d) >= .0099 union all select i, g, ts, 'trade' from t group by all""")
c.execute("""create table hit as select distinct tt.id, e.what, e.i = tt.i same, ((tt.ts - e.ts) // 20 * 20)::int lag from tt join evs e on e.g = tt.g and e.ts between tt.ts - 1399 and tt.ts - 700""")
c.execute(f"copy (select his, soccer, what, same, lag, count(*) n from hit join tt using (id) group by all) to '{out}/hist.parquet'")
c.execute(f"copy (select his, soccer, count(*) n from tt group by all) to '{out}/hist_n.parquet'")
c.execute("create table o2 as select id, k, w.mid from (select id, i, x.k, ts + x.k a from tt, (select unnest([-1000, -1, 1000, 10000, 60000]) k) x) z asof join q1 w on w.i = z.i and w.ts <= z.a")
c.execute(f"""copy (select tt.*, r.* exclude (id), o.* exclude (id) from tt left join (select id, bool_or(what = 'move1c' and lag between 1000 and 1020) fast1c, bool_or(what = 'trade' and lag between 1000 and 1020) fast_trade,
    bool_or(what = 'quote' and lag between 1000 and 1020) fast_quote, bool_or(what = 'move1c' and lag in (1200, 1220)) side1c from hit group by 1) r using (id)
    left join (select id, max(mid) filter (k = -1000) b1000, max(mid) filter (k = -1) b0, max(mid) filter (k = 1000) a1, max(mid) filter (k = 10000) a10, max(mid) filter (k = 60000) a60 from o2 group by 1) o using (id))
    to '{out}/react.parquet' (compression zstd)""")
for n in ("fl0", "f", "match", "t2", "q1", "mv"):
    print(n, c.execute(f"select count(*) from {n}").fetchall())
print("matched by role", c.execute("select f.role, count(*), count(m.fid) from f left join match m using (fid) where f.ts between (select min(ts) / 1000 from q1) and (select max(ts) / 1000 from q1) group by 1").fetchall())
c.close()
os.remove(db)
print(f"{time.time() - began:.0f} s")
