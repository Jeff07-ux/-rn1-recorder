# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122322 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 33.9 | 1175 | 7,312 | -185.72 | -182.77 | -13.63 | 15,889 | 185.72 | -0.19 (0.06) | -0.33 (0.11) | -0.17 (0.16) |
| slow_5s | 33.9 | 1220 | 7,529 | -209.30 | -206.83 | +94.64 | 88,441 | 211.74 | -0.29 (0.06) | -0.36 (0.09) | -0.48 (0.19) |
| edge_1c | 33.9 | 731 | 4,229 | -114.34 | -111.08 | -24.77 | 12,480 | 115.91 | -0.16 (0.10) | -0.31 (0.15) | -0.14 (0.35) |
| day_week | 33.9 | 921 | 5,612 | -138.33 | -135.81 | -9.04 | 15,729 | 141.64 | -0.31 (0.08) | -0.49 (0.14) | -0.18 (0.34) |
| safe_fast | 32.9 | 239 | 1,243 | -16.95 | -14.94 | -27.75 | 4,665 | 18.88 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 32.9 | 264 | 1,544 | -32.07 | -29.78 | +7.10 | 3,881 | 44.70 | -0.01 (0.10) | -0.06 (0.15) | -0.43 (0.29) |
