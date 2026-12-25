"""Record DraftKings odds and scores of all coming and running games from ESPN's public scoreboard, with receive times.

  python -m ingest.book_odds OUT.jsonl.gz SECONDS      no keys; one line per change:
  [received ms, asked ms, sport, game, start, home, away, state, period, clock, home score, away score, home odds, draw odds, away odds, spread, total]
"""
from __future__ import annotations

import asyncio
import gzip
import json
import sys
import time
from datetime import datetime, timedelta, timezone

import aiohttp

URL = "https://site.api.espn.com/apis/site/v2/sports/{}/scoreboard"
FEEDS = {"soccer": ("soccer/all", 20, {}), "nba": ("basketball/nba", 20, {}), "cbb": ("basketball/mens-college-basketball", 20, {"groups": 50}), "cwbb": ("basketball/womens-college-basketball", 60, {"groups": 50})}


def rows(d: dict, sport: str) -> list[list]:
    out = []
    for e in d.get("events") or []:
        c = e["competitions"][0]
        t = {x["homeAway"]: x for x in c["competitors"]}
        if len(t) < 2:
            continue
        o = next((x for x in c.get("odds") or [] if x), {})
        ml = o.get("moneyline") or {}
        price = [((ml.get(k) or {}).get("close") or {}).get("odds") for k in ("home", "draw", "away")]
        s = c.get("status") or e.get("status") or {}
        out.append([sport, e["id"], e["date"], *(t[k]["team"].get("displayName") for k in ("home", "away")), s.get("type", {}).get("state"), s.get("period"), s.get("displayClock"),
                    *(t[k].get("score") for k in ("home", "away")), *price, o.get("spread"), o.get("overUnder")])
    return out


def changed(new: list[list], last: dict) -> list[list]:
    """Rows that differ from the last one of the same game in anything but the clock; remembers them."""
    out = []
    for r in new:
        k, v = (r[0], r[1]), r[2:7] + r[8:]
        if last.get(k) != v:
            last[k] = v
            out.append(r)
    return out


async def main(out: str, seconds: float) -> None:
    end, last, n = time.time() + seconds, {}, {"asked": 0, "failed": 0, "rows": 0}
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=20)) as s:
        with gzip.open(out, "at", encoding="utf8") as f:
            async def feed(sport: str, path: str, every: float, extra: dict, ahead: int) -> None:
                while time.time() < end:
                    day = datetime.now(timezone.utc) - timedelta(hours=5) + timedelta(days=ahead)      # ESPN's days follow US eastern time
                    asked = time.time()
                    try:
                        async with s.get(URL.format(path), params={"dates": day.strftime("%Y%m%d"), "limit": 500, **extra}) as r:
                            n["asked"] += 1
                            if r.status != 200:
                                raise aiohttp.ClientError(f"status {r.status}")
                            got = await r.json(content_type=None)
                        now = time.time()
                        for x in changed(rows(got, sport), last):
                            f.write(json.dumps([int(now * 1000), int(asked * 1000), *x], ensure_ascii=False) + "\n")
                            n["rows"] += 1
                    except (aiohttp.ClientError, asyncio.TimeoutError, ValueError, KeyError) as e:
                        n["failed"] += 1
                        if n["failed"] % 20 == 1:
                            print(sport, repr(e)[:150], flush=True)
                        await asyncio.sleep(20)
                    await asyncio.sleep(max(1, every * (1 if ahead == 0 else 6) - (time.time() - asked)))

            async def report() -> None:
                while time.time() < end:
                    await asyncio.sleep(min(600, max(1, end - time.time())))
                    f.flush()
                    print(datetime.now(timezone.utc).strftime("%H:%M"), n, len(last), "games,", sum(v[7] is not None for v in last.values()), "with odds", flush=True)
            tasks = [asyncio.create_task(feed(k, *v, a)) for k, v in FEEDS.items() for a in (0, 1, 2)]
            await report()
            for t in tasks:                                                    # feeds may be in a long pause
                t.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], float(sys.argv[2])))
