# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122509 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 68.7 | 2493 | 15,141 | -220.48 | -217.59 | -35.56 | 15,889 | 246.21 | -0.21 (0.04) | -0.22 (0.07) | -0.34 (0.18) |
| slow_5s | 68.7 | 2294 | 13,976 | -325.52 | -323.38 | +63.12 | 88,441 | 336.68 | -0.31 (0.05) | -0.34 (0.07) | -0.54 (0.19) |
| edge_1c | 68.7 | 1631 | 9,731 | -210.34 | -207.05 | -22.10 | 12,480 | 210.34 | -0.20 (0.07) | -0.18 (0.10) | -0.40 (0.26) |
| day_week | 68.7 | 2148 | 12,895 | -214.99 | -211.43 | -53.29 | 15,729 | 214.99 | -0.35 (0.06) | -0.37 (0.08) | -0.48 (0.27) |
| safe_fast | 67.7 | 809 | 4,309 | -0.14 | +3.79 | -23.46 | 4,665 | 21.36 | -0.08 (0.07) | +0.09 (0.09) | +0.12 (0.22) |
| safe_now | 67.7 | 451 | 2,604 | -13.79 | -10.36 | +6.84 | 3,881 | 44.70 | -0.07 (0.10) | -0.07 (0.12) | -0.34 (0.25) |
