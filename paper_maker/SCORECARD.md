# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122311 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 22.9 | 918 | 5,803 | -158.82 | -156.12 | -7.16 | 15,889 | 163.73 | -0.19 (0.07) | -0.35 (0.14) | -0.05 (0.18) |
| slow_5s | 22.9 | 913 | 5,653 | -191.84 | -188.47 | +113.30 | 88,441 | 201.16 | -0.26 (0.06) | -0.35 (0.10) | -0.39 (0.22) |
| edge_1c | 22.9 | 535 | 3,273 | -98.21 | -95.19 | -31.41 | 12,480 | 108.46 | -0.13 (0.11) | -0.23 (0.18) | +0.32 (0.35) |
| day_week | 22.9 | 670 | 4,193 | -128.04 | -125.35 | -1.42 | 15,729 | 141.64 | -0.27 (0.10) | -0.45 (0.18) | +0.22 (0.39) |
| safe_fast | 21.9 | 239 | 1,243 | -6.05 | -4.18 | -18.09 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 21.9 | 138 | 838 | -38.60 | -36.44 | -5.07 | 3,881 | 44.70 | -0.07 (0.17) | -0.07 (0.27) | -0.25 (0.34) |
