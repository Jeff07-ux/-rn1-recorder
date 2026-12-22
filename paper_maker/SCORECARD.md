# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122222 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 10.0 | 631 | 3,919 | -151.14 | -147.34 | -12.34 | 15,889 | 151.14 | -0.28 (0.10) | -0.52 (0.19) | -0.00 (0.25) |
| slow_5s | 10.0 | 636 | 3,897 | -191.79 | -188.41 | +119.60 | 88,441 | 191.79 | -0.29 (0.08) | -0.43 (0.14) | -0.47 (0.31) |
| edge_1c | 10.0 | 378 | 2,207 | -85.82 | -82.12 | -44.01 | 12,480 | 85.82 | -0.26 (0.15) | -0.38 (0.24) | +0.48 (0.46) |
| day_week | 10.0 | 482 | 2,943 | -133.27 | -130.79 | -6.93 | 15,729 | 133.27 | -0.37 (0.13) | -0.62 (0.23) | +0.31 (0.53) |
| safe_fast | 9.0 | 172 | 972 | -3.97 | -0.06 | -17.32 | 4,665 | 14.04 | -0.21 (0.16) | -0.04 (0.22) | +0.24 (0.53) |
| safe_now | 9.0 | 63 | 459 | -44.70 | -43.49 | -11.19 | 3,881 | 44.70 | -0.41 (0.23) | -0.38 (0.42) | -0.44 (0.43) |
