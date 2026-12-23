# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122310 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 21.9 | 909 | 5,730 | -159.73 | -156.88 | -7.79 | 15,889 | 163.73 | -0.20 (0.07) | -0.36 (0.14) | -0.05 (0.18) |
| slow_5s | 21.9 | 903 | 5,605 | -192.66 | -189.04 | +114.24 | 88,441 | 201.16 | -0.25 (0.06) | -0.34 (0.10) | -0.39 (0.22) |
| edge_1c | 21.9 | 532 | 3,248 | -101.25 | -97.76 | -32.64 | 12,480 | 108.46 | -0.12 (0.11) | -0.22 (0.18) | +0.32 (0.35) |
| day_week | 21.9 | 665 | 4,163 | -130.79 | -127.93 | -2.46 | 15,729 | 141.64 | -0.27 (0.10) | -0.44 (0.18) | +0.22 (0.39) |
| safe_fast | 20.9 | 239 | 1,243 | -5.47 | -3.92 | -17.95 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 20.9 | 132 | 817 | -38.73 | -36.99 | -4.28 | 3,881 | 44.70 | +0.01 (0.16) | +0.01 (0.27) | -0.25 (0.34) |
