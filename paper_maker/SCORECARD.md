# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122320 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 31.9 | 1134 | 7,107 | -180.43 | -177.17 | -9.69 | 15,889 | 183.87 | -0.17 (0.06) | -0.31 (0.12) | -0.14 (0.17) |
| slow_5s | 31.9 | 1176 | 7,302 | -205.39 | -202.49 | +99.12 | 88,441 | 211.74 | -0.27 (0.06) | -0.34 (0.09) | -0.43 (0.19) |
| edge_1c | 31.9 | 706 | 4,137 | -111.65 | -108.11 | -20.11 | 12,480 | 115.91 | -0.11 (0.09) | -0.25 (0.15) | +0.05 (0.31) |
| day_week | 31.9 | 896 | 5,495 | -137.98 | -135.21 | -5.50 | 15,729 | 141.64 | -0.29 (0.08) | -0.45 (0.14) | -0.13 (0.34) |
| safe_fast | 30.9 | 239 | 1,243 | -16.25 | -14.38 | -27.23 | 4,665 | 18.76 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 30.9 | 248 | 1,478 | -30.42 | -27.66 | +7.40 | 3,881 | 44.70 | -0.03 (0.11) | -0.07 (0.16) | -0.44 (0.30) |
