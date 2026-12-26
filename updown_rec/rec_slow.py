"""Read-only recorder of the slow Bitcoin Up/Down markets (1h, 4h, 1 day). Same program and files as rec.py, only the market names differ. Places no orders, needs no key.

  python rec_slow.py --minutes 330 --root live/btcslow
"""
import argparse
import asyncio
import os
import time
from pathlib import Path

import rec

SLOW = {"1h": (3600, 0), "4h": (14400, 3600), "1d": (86400, 61200)}      # length and first opening after midnight UTC (winter time), seconds


def slugs(now, coins, lead=rec.LEAD_S, tail=rec.TAIL_S):
    out = {}
    for c in coins:
        for k, (n, o) in SLOW.items():
            t = int((now - tail - o) // n) * n + o
            while t <= now + lead:
                if t + n + tail > now:
                    out[f"{c}-updown-{k}-{t}"] = (c, k, t, t + n)
                t += n
    return out


if __name__ == "__main__":
    rec.slugs = slugs
    a = argparse.ArgumentParser()
    a.add_argument("--minutes", type=float, default=330)
    a.add_argument("--root", default="live/btcslow")
    a = a.parse_args()
    run = os.environ.get("GITHUB_RUN_ID") or f"pc{int(time.time())}"
    asyncio.run(rec.Recorder(["btc"], Path(a.root), run).run(a.minutes))
