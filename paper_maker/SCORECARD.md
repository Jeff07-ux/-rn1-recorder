# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122507 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 66.7 | 2373 | 14,432 | -229.82 | -224.45 | -28.45 | 15,889 | 246.21 | -0.21 (0.04) | -0.24 (0.08) | -0.38 (0.18) |
| slow_5s | 66.7 | 2258 | 13,770 | -336.68 | -333.48 | +64.09 | 88,441 | 336.68 | -0.31 (0.05) | -0.34 (0.07) | -0.56 (0.20) |
| edge_1c | 66.7 | 1550 | 9,328 | -196.46 | -187.70 | -20.62 | 12,480 | 196.46 | -0.20 (0.07) | -0.20 (0.10) | -0.44 (0.27) |
| day_week | 66.7 | 2022 | 12,237 | -202.31 | -195.49 | -44.43 | 15,729 | 202.31 | -0.35 (0.06) | -0.37 (0.09) | -0.53 (0.27) |
| safe_fast | 65.7 | 771 | 4,160 | -4.39 | +3.09 | -21.38 | 4,665 | 21.36 | -0.04 (0.07) | +0.09 (0.09) | +0.08 (0.22) |
| safe_now | 65.7 | 393 | 2,279 | -17.23 | -10.11 | +9.91 | 3,881 | 44.70 | -0.01 (0.10) | -0.05 (0.13) | -0.42 (0.25) |
