# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122409 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 44.8 | 1368 | 8,390 | -217.63 | -215.01 | -19.89 | 15,889 | 217.63 | -0.20 (0.06) | -0.35 (0.11) | -0.21 (0.15) |
| slow_5s | 44.8 | 1403 | 8,599 | -268.02 | -265.12 | +85.36 | 88,441 | 268.02 | -0.29 (0.05) | -0.33 (0.08) | -0.50 (0.17) |
| edge_1c | 44.8 | 890 | 5,275 | -151.28 | -148.01 | -22.51 | 12,480 | 151.28 | -0.16 (0.09) | -0.32 (0.14) | -0.09 (0.31) |
| day_week | 44.8 | 1138 | 6,910 | -179.27 | -176.53 | -20.95 | 15,729 | 179.27 | -0.32 (0.07) | -0.50 (0.12) | -0.23 (0.30) |
| safe_fast | 43.8 | 338 | 1,932 | -14.24 | -11.59 | -28.56 | 4,665 | 21.36 | -0.16 (0.10) | -0.05 (0.14) | +0.14 (0.31) |
| safe_now | 43.8 | 275 | 1,594 | -22.62 | -20.87 | +4.70 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
