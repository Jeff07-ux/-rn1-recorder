# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122600 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 83.6 | 2785 | 16,721 | -224.67 | -222.23 | -41.93 | 15,889 | 246.21 | -0.20 (0.04) | -0.23 (0.07) | -0.32 (0.16) |
| slow_5s | 83.6 | 2352 | 14,236 | -347.90 | -345.87 | +62.73 | 88,441 | 347.90 | -0.31 (0.05) | -0.35 (0.07) | -0.55 (0.19) |
| edge_1c | 83.6 | 1909 | 11,185 | -187.56 | -185.23 | -13.20 | 12,480 | 220.13 | -0.15 (0.06) | -0.15 (0.09) | -0.19 (0.24) |
| day_week | 83.6 | 2633 | 15,297 | -210.63 | -208.23 | -65.46 | 15,729 | 224.56 | -0.32 (0.05) | -0.36 (0.08) | -0.39 (0.23) |
| safe_fast | 82.6 | 946 | 4,977 | +18.66 | +22.19 | -17.52 | 4,665 | 21.36 | -0.05 (0.07) | +0.08 (0.08) | +0.10 (0.21) |
| safe_now | 82.6 | 633 | 3,295 | -2.61 | -0.40 | +14.97 | 3,881 | 44.70 | +0.02 (0.08) | +0.02 (0.10) | -0.08 (0.22) |
