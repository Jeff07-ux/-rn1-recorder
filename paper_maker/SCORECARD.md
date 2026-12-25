# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122518 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 77.7 | 2705 | 16,295 | -220.22 | -217.16 | -43.09 | 15,889 | 246.21 | -0.21 (0.04) | -0.21 (0.07) | -0.31 (0.17) |
| slow_5s | 77.7 | 2331 | 14,174 | -341.18 | -339.17 | +60.91 | 88,441 | 341.18 | -0.31 (0.05) | -0.34 (0.07) | -0.54 (0.19) |
| edge_1c | 77.7 | 1800 | 10,564 | -174.83 | -171.63 | -17.16 | 12,480 | 220.13 | -0.17 (0.07) | -0.14 (0.09) | -0.31 (0.25) |
| day_week | 77.7 | 2441 | 14,343 | -193.51 | -190.78 | -55.78 | 15,729 | 224.56 | -0.32 (0.05) | -0.33 (0.08) | -0.42 (0.24) |
| safe_fast | 76.7 | 901 | 4,748 | +13.96 | +17.31 | -17.49 | 4,665 | 21.36 | -0.09 (0.07) | +0.07 (0.09) | +0.10 (0.21) |
| safe_now | 76.7 | 563 | 3,076 | -5.03 | -2.31 | +14.07 | 3,881 | 44.70 | +0.02 (0.08) | +0.03 (0.11) | -0.14 (0.24) |
