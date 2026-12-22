"""Run the read-only order-book recorder. It places no orders.

Usage: python record.py [--max-markets 200] [--horizon-h 12] [--lookback-h 6] [--hours 5.5] [--window 0.10]
"""
import argparse

from rn1bot.recorder import main

p = argparse.ArgumentParser()
p.add_argument("--max-markets", type=int, default=200)
p.add_argument("--horizon-h", type=float, default=12.0)
p.add_argument("--lookback-h", type=float, default=6.0)
p.add_argument("--hours", type=float, default=None)
p.add_argument("--window", type=float, default=0.10)
p.add_argument("--mode", choices=["sports", "rewards", "rewards_tail", "rewards_small", "btc", "levels", "finance"], default="sports")
a = p.parse_args()
main(a.max_markets, a.horizon_h, a.lookback_h, a.hours, a.window, a.mode)
