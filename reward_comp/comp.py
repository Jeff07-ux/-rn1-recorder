"""Records Polymarket's published competition number of every reward market, once every 15 minutes. Read only: no orders, no keys.

Source: https://clob.polymarket.com/rewards/markets/multi, field market_competitiveness. On 2026-12-25 it was close to the other makers'
reward score divided by the daily pool (middle ratio 1.01 on 610 markets); Polymarket gives no formula, so that meaning is inferred.
One file per snapshot: data/recorder/YYYYMMDD/HH_MMSS_comp.json.gz = {"t": unix seconds, "cols": [...], "rows": [[...], ...]}.
Usage: python reward_comp/comp.py --minutes 330
"""
import argparse
import gzip
import json
import time
from datetime import datetime, timezone
from pathlib import Path

URL = "https://clob.polymarket.com/rewards/markets/multi"
COLS = ["condition_id", "first_token", "competitiveness", "rate_per_day", "min_size", "max_spread"]
ROOT = Path("data/recorder")


def rows(markets: list, now: float) -> list:
    day, out = datetime.fromtimestamp(now, timezone.utc).strftime("%Y-%m-%d"), []
    for m in markets:
        rate = sum(float(c.get("rate_per_day") or 0) for c in m.get("rewards_config") or []
                   if (c.get("start_date") or "0") <= day <= (c.get("end_date") or "9999"))
        if rate > 0 and m.get("tokens"):
            n = m.get("market_competitiveness")
            out.append([m["condition_id"].lower(), m["tokens"][0]["token_id"], None if n is None else float(n), rate,
                        float(m.get("rewards_min_size") or 0), float(m.get("rewards_max_spread") or 0)])
    return out


def snapshot(get, now: float) -> list:
    """get(cursor) returns one page; pages come with the biggest pools first. An error on any page is passed on: no partial snapshot."""
    seen, cur = {}, None
    for _ in range(60):
        body = get(cur)
        page = body.get("data") or []
        for r in rows(page, now):
            seen.setdefault(r[0], r)
        cur = body.get("next_cursor")
        if not cur or cur == "LTE=" or not any(float(c.get("rate_per_day") or 0) > 0 for m in page for c in m.get("rewards_config") or []):
            break
    return list(seen.values())


def save(rows: list, now: float, root: Path) -> Path:
    d = datetime.fromtimestamp(now, timezone.utc)
    f = root / d.strftime("%Y%m%d") / d.strftime("%H_%M%S_comp.json.gz")
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = f.with_suffix(".tmp")
    tmp.write_bytes(gzip.compress(json.dumps({"t": now, "cols": COLS, "rows": rows}).encode()))
    tmp.replace(f)
    return f


def next_quarter(now: float) -> int:
    return (int(now) // 900 + 1) * 900


def main(minutes: float) -> None:
    import requests
    s, end = requests.Session(), time.time() + minutes * 60

    def get(cur):
        p = {"page_size": 500, "order_by": "rate_per_day", "position": "DESC", **({"next_cursor": cur} if cur else {})}
        r = s.get(URL, params=p, timeout=30)
        r.raise_for_status()
        return r.json()

    while True:
        for wait in (5, 20, 60, 0):
            t = time.time()
            try:
                got = snapshot(get, t)
                if not got:
                    raise ValueError("empty list")
                f = save(got, int(t), ROOT)
                print(f"{f.name}: {len(got)} markets, {sum(r[2] is None for r in got)} without a number, "
                      f"{f.stat().st_size / 1000:.0f} kB, {time.time() - t:.1f} s", flush=True)
                break
            except (requests.RequestException, ValueError) as e:
                print(f"error: {type(e).__name__}: {str(e)[:160]}", flush=True)
                time.sleep(wait)
        nxt = next_quarter(time.time())
        if nxt >= end:
            break
        time.sleep(nxt - time.time())


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--minutes", type=float, default=1)
    main(a.parse_args().minutes)
