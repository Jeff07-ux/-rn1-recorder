# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122412 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 47.8 | 1368 | 8,390 | -218.38 | -215.66 | -18.86 | 15,889 | 218.38 | -0.20 (0.06) | -0.35 (0.11) | -0.21 (0.15) |
| slow_5s | 47.8 | 1441 | 8,831 | -261.59 | -258.00 | +90.79 | 88,441 | 268.02 | -0.29 (0.05) | -0.33 (0.08) | -0.48 (0.17) |
| edge_1c | 47.8 | 910 | 5,388 | -147.52 | -144.43 | -20.43 | 12,480 | 151.28 | -0.15 (0.08) | -0.30 (0.14) | -0.05 (0.30) |
| day_week | 47.8 | 1178 | 7,154 | -175.03 | -172.08 | -22.93 | 15,729 | 179.27 | -0.31 (0.07) | -0.48 (0.12) | -0.21 (0.29) |
| safe_fast | 46.8 | 352 | 2,010 | -13.19 | -10.39 | -29.79 | 4,665 | 21.36 | -0.15 (0.10) | -0.06 (0.13) | +0.13 (0.30) |
| safe_now | 46.8 | 275 | 1,594 | -22.22 | -20.43 | +4.48 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
