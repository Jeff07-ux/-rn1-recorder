"""Hourly paper-trading step for the rewards bot (run by .github/workflows/paper-rewards.yml).
Replays every new finished hour of the rewards recorder with virtual orders; places no real orders."""
import os

from rn1bot.paper_rewards import run

run(do_fetch=True, start_after=os.getenv("PAPER_START_AFTER") or None)
