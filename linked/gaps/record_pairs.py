"""B2 recorder: live books of all SAFE and UNSURE pairs. Reads public data only: no account, no key, no orders.
python -m gaps.record_pairs --days 7        Same command goes on after a stop (the end date is kept in data/linked/until.txt).
Every CYCLE hours the list of open markets is loaded again, so new daily markets join. One folder per cycle: data/linked/c_<time>."""
import argparse
import asyncio
import json
import os
import shutil
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from pmr.collect import Api, GAMMA
from pmr.recorder import Feed, Store, listen
from .linked import find_pairs, read_events, write_md

ROOT = Path(__file__).resolve().parents[1]
CYCLE_H, SHARD, SAVE_S, MIN_FREE_GB = 4.0, 400, 300.0, 3.0


class SlimStore(Store):
    """Keeps only the YES books (the NO book is the same book mirrored) and the needed columns: about a third of the space."""

    def __init__(self, root, tokens):
        super().__init__(root)
        self.tokens = set(tokens)

    def save(self, feed):
        keep = ("recv_ms", "exchange_ms", "token", "kind", "side", "price", "size")
        rows = sorted((r for r in feed.books if r["token"] in self.tokens), key=lambda r: r["token"])       # stable: order inside a book stays
        feed.books.clear()
        feed.books.extend({k: r[k] for k in keep} for r in rows)
        feed.gaps[:] = [g for g in feed.gaps if g["token"] in self.tokens]
        super().save(feed)


def scan():
    """Pairs of all markets that are open now. Only the fields the finder needs are kept in memory."""
    api, cur, ms = Api(), None, []
    while True:
        r = api.get(GAMMA + "/events/keyset", {"closed": "false", "limit": 100, **({"after_cursor": cur} if cur else {})})
        ms += read_events(r.get("events") or [])
        cur = r.get("next_cursor")
        if not cur or not r.get("events"):
            break
    return [p for p in find_pairs(ms) if p["label"] != "REJECT"], len(ms), api.bytes


def shards(pairs, size=SHARD):
    """Both sides of a pair next to each other, so a lost line hits few pairs."""
    seen = dict.fromkeys(t for p in sorted(pairs, key=lambda p: (p["kind"], p["b"]["event"], p["b"]["id"])) for t in (p["b"]["yes"], p["a"]["yes"]))
    t = list(seen)
    return [t[i:i + size] for i in range(0, len(t), size)]


def log(root, text):
    line = f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S} {text}"
    print(line, flush=True)
    with open(root / "log.txt", "a", encoding="utf8") as f:
        f.write(line + "\n")


async def run(root, until, cycle_h):
    pairs, n, b = await asyncio.to_thread(scan)
    while time.time() < until:
        if shutil.disk_usage(root).free < MIN_FREE_GB * 1e9:
            return log(root, f"stopped: less than {MIN_FREE_GB:.0f} GB free on the disk")
        stop = min(until, time.time() + cycle_h * 3600)
        folder = root / f"c_{datetime.now(timezone.utc):%Y%m%d_%H%M%S}"
        folder.mkdir()
        with open(folder / "pairs.jsonl", "w", encoding="utf8") as f:
            f.writelines(json.dumps(p) + "\n" for p in pairs)
        write_md(pairs, root / "pairs_now.md")
        S = shards(pairs)
        log(root, f"cycle {folder.name}: open Yes/No markets {n}, pairs {dict(Counter(p['label'] for p in pairs))}, books {sum(map(len, S))}, lines {len(S)}, list {b / 1e6:.0f} MB")
        feeds = [Feed() for _ in S]
        jobs = [asyncio.create_task(listen(s, f, SlimStore(folder / f"shard{i:02d}", s), stop, save_every=SAVE_S + 7 * i)) for i, (s, f) in enumerate(zip(S, feeds))]
        await asyncio.sleep(max(0, stop - time.time() - 420))
        fresh = asyncio.create_task(asyncio.to_thread(scan)) if stop < until else None       # the next list is ready when this cycle ends
        done = await asyncio.gather(*jobs, return_exceptions=True)
        bad = [repr(x)[:120] for x in done if isinstance(x, BaseException)]
        total = sum((x for x in done if not isinstance(x, BaseException)), Counter())
        log(root, f"end {folder.name}: {dict(total)}, compared {sum(f.compared for f in feeds)}, mismatches {sum(f.mismatches for f in feeds)}" + (f", FAILED {bad}" if bad else ""))
        if fresh:
            try:
                pairs, n, b = await fresh
            except Exception as e:
                log(root, f"list not loaded ({type(e).__name__}), the old pairs stay")
    log(root, "finished")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--days", type=float, default=7)
    a.add_argument("--cycle", type=float, default=CYCLE_H)
    a.add_argument("--out", type=Path, default=ROOT / "data" / "linked")
    a = a.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    u = a.out / "until.txt"
    if not u.exists():
        u.write_text(str(time.time() + a.days * 86400))
    (a.out / "pid.txt").write_text(str(os.getpid()))
    asyncio.run(run(a.out, float(u.read_text()), a.cycle))
