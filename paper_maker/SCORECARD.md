# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122223 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 11.0 | 703 | 4,350 | -156.97 | -153.06 | -10.36 | 15,889 | 156.97 | -0.26 (0.09) | -0.48 (0.18) | -0.06 (0.23) |
| slow_5s | 11.0 | 697 | 4,241 | -191.04 | -186.52 | +118.87 | 88,441 | 191.79 | -0.29 (0.07) | -0.43 (0.13) | -0.50 (0.28) |
| edge_1c | 11.0 | 419 | 2,407 | -94.41 | -91.16 | -40.17 | 12,480 | 94.41 | -0.21 (0.14) | -0.36 (0.22) | +0.38 (0.43) |
| day_week | 11.0 | 536 | 3,254 | -137.07 | -134.32 | -4.61 | 15,729 | 137.07 | -0.35 (0.12) | -0.58 (0.22) | +0.22 (0.49) |
| safe_fast | 10.0 | 205 | 1,086 | -2.19 | +0.16 | -15.48 | 4,665 | 14.04 | -0.13 (0.15) | +0.03 (0.19) | +0.22 (0.46) |
| safe_now | 10.0 | 63 | 459 | -41.55 | -40.36 | -10.75 | 3,881 | 44.70 | -0.41 (0.23) | -0.38 (0.42) | -0.44 (0.43) |
