# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122316 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 27.9 | 1028 | 6,532 | -180.59 | -177.43 | -5.33 | 15,889 | 183.87 | -0.19 (0.06) | -0.36 (0.13) | -0.18 (0.18) |
| slow_5s | 27.9 | 1066 | 6,601 | -206.28 | -203.29 | +102.74 | 88,441 | 211.74 | -0.30 (0.06) | -0.38 (0.09) | -0.50 (0.21) |
| edge_1c | 27.9 | 637 | 3,867 | -112.47 | -108.97 | -24.58 | 12,480 | 115.37 | -0.16 (0.09) | -0.29 (0.16) | +0.05 (0.34) |
| day_week | 27.9 | 790 | 4,936 | -136.07 | -133.74 | -3.52 | 15,729 | 141.64 | -0.32 (0.09) | -0.49 (0.16) | -0.16 (0.38) |
| safe_fast | 26.9 | 239 | 1,243 | -10.36 | -8.72 | -23.80 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 26.9 | 202 | 1,256 | -34.08 | -31.30 | +1.36 | 3,881 | 44.70 | -0.09 (0.13) | -0.09 (0.19) | -0.47 (0.37) |
