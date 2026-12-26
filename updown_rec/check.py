"""Quality report of a recording: python check.py "data/live/*/*"  (add --json to get one line for the alert)."""
import json
import sys
from collections import defaultdict

from load import connect


def replay(rows):
    """Rebuild each book from snapshots and changes. Compare the best prices with those the exchange sent, and with snapshots we asked for."""
    book, res = {}, defaultdict(int)
    pend, key, last = [], None, None

    def judge():
        """After the last change of one moment: does our best price equal the one the exchange sent with it?"""
        nonlocal last
        if last:
            b, bid, ask = last[1], last[2], last[3]
            mb, ma = max(b[0], default=0.0), min(b[1], default=1.0)
            res["checked"] += 1
            res["same_best"] += abs(mb - (bid or 0.0)) < 1e-9 and abs(ma - (ask or 1.0)) < 1e-9
            res["crossed"] += mb >= ma
            last = None

    def close_snap():
        nonlocal pend, key
        if key is None:
            return
        slug, up, snap, src = key
        new = [{p: q for s, p, q in pend if s == side and p is not None and q} for side in (0, 1)]
        if src == 1 and (slug, up) in book:                       # asked for by us: compare, do not replace
            res["asked"] += 1
            old = book[slug, up]
            top = lambda b: (max(b[0], default=None), min(b[1], default=None))
            res["asked_same_best"] += top(old) == top(new)
        else:
            book[slug, up] = new
            res["snapshots"] += 1
        pend, key = [], None

    for slug, up, kind, side, price, size, bid, ask, seq, snap, src, ts in rows:
        if last and (kind == 1 or last[0] != (slug, up, ts)):
            judge()
        k = (slug, up, snap, src) if kind == 1 else None
        if k != key:
            close_snap()
        if kind == 1:
            key = k
            pend.append((side, price, size))
        elif kind == 0:
            b = book.get((slug, up))
            if b is None:
                res["change_before_snapshot"] += 1
                continue
            if size:
                b[side][price] = size
            else:
                b[side].pop(price, None)
            res["changes"] += 1
            last = ((slug, up, ts), b, bid, ask)
    judge()
    close_snap()
    return dict(res)


def report(pattern: str, deep: bool = True) -> dict:
    db, r = connect(pattern), {}
    one = lambda q: db.execute(q).fetchone()
    r["rows"], r["markets"], r["first"], r["last"] = one("select count(*), count(distinct slug), min(rt), max(rt) from book")
    r["doubles_removed"] = one("select count(*) from raw_book")[0] - r["rows"]
    r["number_jumps"], r["missing_messages"] = one("""select count(*), coalesce(sum(d - 1), 0) from
        (select seq - lag(seq) over (partition by slug, up order by seq) d from book where kind = 0) where d > 1""")
    r["longest_silence_ms"] = one("select max(d) from (select rt - lag(rt) over (order by rt) d from book)")[0]
    r["delay_ms_median"], r["delay_ms_99"] = one("select quantile_cont(rt - ts, .5), quantile_cont(rt - ts, .99) from book where kind = 0")
    r["reconnects"] = one("select count(*) from health where event = 'reconnect'")[0]
    r["clock_error_ms"] = [round(x[0], 1) for x in db.execute("select delay_ms from health where event = 'clock' order by rt").fetchall()][:12]
    r["closed_markets"], r["with_result"], r["result_matches_prices"], r["no_strike"] = one(f"""select count(*), count(outcome),
        count(*) filter ((final >= strike) = (outcome = 'Up')), count(*) filter (strike is null) from markets where close < {r['last']} - 300000""")
    r["feeds"] = {f"{x}_{c}": [n, g] for x, c, n, g in db.execute("""select x, coin, count(*), max(d) from
        (select x, coin, rt - lag(rt) over (partition by x, coin order by rt) d from quotes) group by all""").fetchall()}
    if deep:
        cur = db.execute("select slug, up, kind, side, price, size, bid, ask, seq, snap, src, ts from book where kind < 2 and up = 1 order by slug, rt, n")
        r["replay"] = replay(iter(lambda: cur.fetchone(), None))
    return r


if __name__ == "__main__":
    out = report(sys.argv[1], "--json" not in sys.argv)
    print(json.dumps(out) if "--json" in sys.argv else "\n".join(f"{k:24} {v}" for k, v in out.items()))
