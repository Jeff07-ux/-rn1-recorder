# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122221 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 9.0 | 421 | 2,760 | -119.35 | -115.69 | -5.31 | 15,889 | 119.35 | -0.31 (0.13) | -0.46 (0.21) | +0.00 (0.24) |
| slow_5s | 9.0 | 436 | 2,770 | -142.21 | -138.49 | +130.37 | 88,441 | 142.21 | -0.30 (0.10) | -0.41 (0.14) | -0.37 (0.30) |
| edge_1c | 9.0 | 232 | 1,511 | -68.87 | -65.09 | -40.07 | 12,480 | 68.87 | -0.43 (0.20) | -0.41 (0.33) | -0.43 (0.42) |
| day_week | 9.0 | 307 | 1,990 | -105.19 | -101.81 | -5.09 | 15,729 | 105.19 | -0.45 (0.18) | -0.66 (0.30) | -0.24 (0.35) |
| safe_fast | 8.0 | 118 | 716 | -14.04 | -11.32 | -18.26 | 4,665 | 14.04 | -0.26 (0.21) | -0.07 (0.30) | -0.21 (0.48) |
| safe_now | 8.0 | 63 | 459 | -41.86 | -41.01 | -10.72 | 3,881 | 41.86 | -0.41 (0.23) | -0.38 (0.42) | -0.44 (0.43) |
