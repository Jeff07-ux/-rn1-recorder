# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122523 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 82.6 | 2773 | 16,678 | -226.98 | -224.25 | -42.37 | 15,889 | 246.21 | -0.20 (0.04) | -0.23 (0.07) | -0.32 (0.16) |
| slow_5s | 82.6 | 2352 | 14,236 | -347.61 | -345.26 | +62.83 | 88,441 | 347.61 | -0.31 (0.05) | -0.35 (0.07) | -0.55 (0.19) |
| edge_1c | 82.6 | 1900 | 11,133 | -188.97 | -185.96 | -11.89 | 12,480 | 220.13 | -0.16 (0.06) | -0.15 (0.09) | -0.20 (0.24) |
| day_week | 82.6 | 2613 | 15,176 | -211.93 | -209.10 | -63.88 | 15,729 | 224.56 | -0.32 (0.05) | -0.36 (0.08) | -0.39 (0.23) |
| safe_fast | 81.6 | 942 | 4,942 | +16.93 | +21.04 | -17.93 | 4,665 | 21.36 | -0.05 (0.07) | +0.09 (0.08) | +0.10 (0.21) |
| safe_now | 81.6 | 624 | 3,250 | -4.68 | -1.89 | +15.61 | 3,881 | 44.70 | +0.02 (0.08) | +0.02 (0.10) | -0.12 (0.22) |
