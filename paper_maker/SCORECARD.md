# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122511 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 70.7 | 2558 | 15,478 | -222.27 | -219.04 | -37.22 | 15,889 | 246.21 | -0.21 (0.04) | -0.22 (0.07) | -0.35 (0.17) |
| slow_5s | 70.7 | 2302 | 14,014 | -330.41 | -328.38 | +62.90 | 88,441 | 336.68 | -0.31 (0.05) | -0.34 (0.07) | -0.53 (0.19) |
| edge_1c | 70.7 | 1675 | 9,960 | -216.86 | -213.43 | -22.22 | 12,480 | 220.13 | -0.20 (0.07) | -0.18 (0.10) | -0.41 (0.26) |
| day_week | 70.7 | 2215 | 13,205 | -220.93 | -217.72 | -52.97 | 15,729 | 224.56 | -0.35 (0.06) | -0.35 (0.08) | -0.47 (0.26) |
| safe_fast | 69.7 | 833 | 4,399 | +0.38 | +3.99 | -22.13 | 4,665 | 21.36 | -0.07 (0.07) | +0.09 (0.09) | +0.12 (0.22) |
| safe_now | 69.7 | 483 | 2,732 | -14.29 | -11.18 | +7.09 | 3,881 | 44.70 | -0.05 (0.09) | -0.05 (0.11) | -0.30 (0.24) |
