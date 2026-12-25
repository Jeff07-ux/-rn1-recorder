# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122521 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 80.6 | 2731 | 16,429 | -226.76 | -223.72 | -45.50 | 15,889 | 246.21 | -0.20 (0.04) | -0.21 (0.07) | -0.31 (0.16) |
| slow_5s | 80.6 | 2349 | 14,216 | -345.56 | -343.52 | +59.98 | 88,441 | 345.56 | -0.31 (0.05) | -0.35 (0.07) | -0.55 (0.19) |
| edge_1c | 80.6 | 1857 | 10,882 | -187.34 | -184.78 | -15.12 | 12,480 | 220.13 | -0.16 (0.06) | -0.14 (0.09) | -0.21 (0.25) |
| day_week | 80.6 | 2521 | 14,701 | -206.46 | -204.14 | -60.99 | 15,729 | 224.56 | -0.32 (0.05) | -0.33 (0.08) | -0.39 (0.24) |
| safe_fast | 79.7 | 924 | 4,826 | +15.61 | +18.82 | -16.88 | 4,665 | 21.36 | -0.07 (0.07) | +0.08 (0.08) | +0.12 (0.21) |
| safe_now | 79.7 | 613 | 3,218 | -2.88 | -0.58 | +14.59 | 3,881 | 44.70 | +0.01 (0.08) | +0.00 (0.10) | -0.11 (0.22) |
