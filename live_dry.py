"""Dry-run live engine of the rewards maker (run by .github/workflows/live-dry.yml).

It reads the public Polymarket market websocket, runs the paper strategy on the live feed and logs the orders it
WOULD place. It sends no orders and uses no secrets (rn1bot/live_maker.py has no signing or order code).

  python live_dry.py run --full-hours 1 --profiles pilot1,pilot2 --out live_dry
      warm-up until the next UTC hour, then N whole hours, then stop
  python live_dry.py compare --out live_dry [--wait-min 45]
      for every whole live hour without a report: replay the recorded hour (release rwd-YYYYMMDD) from the
      live account's starting point and write live_dry/COMPARE_<YYYYMMDD_HH>.md
"""
import argparse
import os
from pathlib import Path

import pandas as pd

p = argparse.ArgumentParser()
p.add_argument("cmd", choices=["run", "compare"])
p.add_argument("--full-hours", type=int, default=1)
p.add_argument("--profiles", default="pilot1,pilot2")
p.add_argument("--out", default="live_dry")
p.add_argument("--wait-min", type=float, default=45.0)
a = p.parse_args()
out = Path(a.out)

if a.cmd == "run":
    from rn1bot.live_maker import main
    main(a.profiles, None, out, a.full_hours)
else:
    from rn1bot.live_compare import main
    hours = set()
    for led in out.glob("*/ledger.csv"):
        d = pd.read_csv(led, dtype={"hour": str})
        hours |= set(d.loc[d.hours_covered >= 0.98, "hour"])
    todo = sorted(h for h in hours if not (out / f"COMPARE_{h.replace('/', '_')}.md").exists())
    print(f"hours to compare: {todo}", flush=True)
    dest = Path(os.getenv("RUNNER_TEMP", "rec_cache")) / "rec"
    for i, h in enumerate(todo):
        main(h, out, dest, a.wait_min if i == len(todo) - 1 else 5.0)
