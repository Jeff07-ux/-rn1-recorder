# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122510 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 69.7 | 2518 | 15,293 | -224.95 | -222.09 | -36.70 | 15,889 | 246.21 | -0.22 (0.04) | -0.22 (0.07) | -0.36 (0.18) |
| slow_5s | 69.7 | 2297 | 13,995 | -330.15 | -327.92 | +63.81 | 88,441 | 336.68 | -0.31 (0.05) | -0.34 (0.07) | -0.54 (0.19) |
| edge_1c | 69.7 | 1653 | 9,865 | -220.13 | -216.77 | -22.49 | 12,480 | 220.13 | -0.20 (0.07) | -0.18 (0.10) | -0.41 (0.26) |
| day_week | 69.7 | 2171 | 13,032 | -224.56 | -221.43 | -53.11 | 15,729 | 224.56 | -0.35 (0.06) | -0.36 (0.08) | -0.47 (0.26) |
| safe_fast | 68.7 | 822 | 4,362 | -1.16 | +2.44 | -22.40 | 4,665 | 21.36 | -0.08 (0.07) | +0.09 (0.09) | +0.12 (0.22) |
| safe_now | 68.7 | 464 | 2,680 | -17.05 | -13.56 | +6.61 | 3,881 | 44.70 | -0.06 (0.09) | -0.06 (0.11) | -0.32 (0.24) |
