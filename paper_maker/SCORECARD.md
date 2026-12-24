# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122415 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 50.8 | 1621 | 9,891 | -246.21 | -242.53 | -30.26 | 15,889 | 246.21 | -0.21 (0.05) | -0.33 (0.10) | -0.31 (0.16) |
| slow_5s | 50.8 | 1705 | 10,332 | -307.95 | -304.22 | +73.82 | 88,441 | 307.95 | -0.30 (0.05) | -0.33 (0.08) | -0.45 (0.17) |
| edge_1c | 50.8 | 1089 | 6,469 | -180.69 | -177.15 | -32.34 | 12,480 | 180.69 | -0.19 (0.09) | -0.25 (0.14) | -0.20 (0.28) |
| day_week | 50.8 | 1415 | 8,501 | -191.55 | -187.98 | -32.29 | 15,729 | 191.55 | -0.33 (0.07) | -0.44 (0.11) | -0.22 (0.28) |
| safe_fast | 49.8 | 467 | 2,629 | -15.61 | -12.48 | -29.20 | 4,665 | 21.36 | -0.08 (0.08) | +0.01 (0.12) | +0.12 (0.29) |
| safe_now | 49.8 | 275 | 1,594 | -13.20 | -11.64 | +8.66 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
