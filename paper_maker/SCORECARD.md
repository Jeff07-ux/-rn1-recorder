# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122306 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 17.9 | 844 | 5,259 | -161.44 | -157.71 | -8.59 | 15,889 | 161.44 | -0.21 (0.08) | -0.39 (0.15) | -0.05 (0.19) |
| slow_5s | 17.9 | 826 | 5,068 | -194.18 | -190.68 | +115.42 | 88,441 | 194.18 | -0.26 (0.06) | -0.36 (0.11) | -0.38 (0.24) |
| edge_1c | 17.9 | 490 | 2,858 | -102.49 | -99.67 | -34.94 | 12,480 | 102.97 | -0.15 (0.12) | -0.27 (0.19) | +0.30 (0.38) |
| day_week | 17.9 | 614 | 3,757 | -134.66 | -132.16 | -2.24 | 15,729 | 137.07 | -0.29 (0.11) | -0.48 (0.19) | +0.21 (0.43) |
| safe_fast | 16.9 | 239 | 1,243 | -6.01 | -4.28 | -18.04 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 16.9 | 107 | 593 | -38.96 | -38.02 | -7.78 | 3,881 | 44.70 | -0.10 (0.19) | -0.06 (0.31) | -0.23 (0.34) |
