"""Read recordings. Runs overlap by a few minutes on purpose, so no gap appears at a restart; these views remove the double rows.

  db = connect("data/live/*/*")           a DuckDB connection with views book, quotes, trades, markets, health
"""
import glob

import duckdb

KEY = {"quotes": "x, coin", "trades": "x, coin", "twap": "coin, kind"}


def connect(pattern: str) -> duckdb.DuckDBPyConnection:
    db = duckdb.connect()
    db.execute("set preserve_insertion_order = false")
    for s in ("book", "quotes", "trades", "twap", "markets", "health"):
        files = [f.replace("\\", "/") for p in (f"{pattern}_{s}_*.parquet",) for f in glob.glob(p)]
        if not files:
            continue
        run = r"regexp_extract(filename, '_" + s + r"_(pc[0-9]+|[0-9]+)[_.]', 1)"
        db.execute(f"create view raw_{s} as select *, {run} as run from read_parquet({files}, filename = true)")
        if s == "book":
            # A change has a number, so a double is exact. For snapshots and trades the older run counts until it ends.
            db.execute("""create view book as
              with e as (select slug, run, max(rt) last from raw_book group by all),
                   o as (select a.slug, a.run, max(b.last) until from e a join e b on a.slug = b.slug and b.last < a.last group by all)
              select * exclude (filename, d) from (select *, row_number() over (partition by slug, up, seq order by rt) d from raw_book where kind = 0) where d = 1
              union all by name
              select r.* exclude (filename) from raw_book r left join o on r.slug = o.slug and r.run = o.run where kind = 1 or (kind = 2 and (o.until is null or r.rt > o.until))""")
        elif s in KEY:
            k = KEY[s]
            on = " and ".join(f"a.{c.strip()} = b.{c.strip()}" for c in k.split(","))
            on2 = " and ".join(f"r.{c.strip()} = o.{c.strip()}" for c in k.split(","))
            sel = ", ".join("a." + c.strip() for c in k.split(","))
            db.execute(f"""create view {s} as
              with e as (select {k}, run, max(rt) last from raw_{s} group by all),
                   o as (select {sel}, a.run, max(b.last) until from e a join e b on {on} and b.last < a.last group by all)
              select r.* exclude (filename) from raw_{s} r left join o on {on2} and r.run = o.run where o.until is null or r.rt > o.until""")
        elif s == "markets":
            db.execute("""create view markets as select * exclude (filename, d) from
              (select *, row_number() over (partition by slug order by (outcome is not null) desc, (final is not null) desc, (strike is not null) desc, rt desc) d from raw_markets) where d = 1""")
        else:
            db.execute("create view health as select * exclude (filename) from raw_health")
    return db
