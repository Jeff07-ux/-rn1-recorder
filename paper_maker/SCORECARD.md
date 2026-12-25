# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122513 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 72.7 | 2636 | 15,893 | -211.20 | -208.42 | -38.79 | 15,889 | 246.21 | -0.21 (0.04) | -0.21 (0.07) | -0.33 (0.17) |
| slow_5s | 72.7 | 2309 | 14,044 | -331.87 | -329.90 | +66.94 | 88,441 | 336.68 | -0.31 (0.05) | -0.34 (0.07) | -0.54 (0.19) |
| edge_1c | 72.7 | 1709 | 10,188 | -204.64 | -201.19 | -30.58 | 12,480 | 220.13 | -0.19 (0.07) | -0.17 (0.10) | -0.38 (0.25) |
| day_week | 72.7 | 2309 | 13,721 | -205.60 | -203.34 | -61.70 | 15,729 | 224.56 | -0.34 (0.06) | -0.35 (0.08) | -0.47 (0.25) |
| safe_fast | 71.7 | 867 | 4,627 | -2.08 | +2.30 | -30.83 | 4,665 | 21.36 | -0.10 (0.07) | +0.06 (0.09) | +0.06 (0.21) |
| safe_now | 71.7 | 522 | 2,937 | -15.33 | -12.22 | +2.68 | 3,881 | 44.70 | -0.00 (0.09) | +0.01 (0.11) | -0.20 (0.24) |
