# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122517 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 76.7 | 2705 | 16,295 | -215.97 | -213.46 | -41.59 | 15,889 | 246.21 | -0.21 (0.04) | -0.21 (0.07) | -0.31 (0.17) |
| slow_5s | 76.7 | 2331 | 14,174 | -338.27 | -336.75 | +62.05 | 88,441 | 338.27 | -0.31 (0.05) | -0.34 (0.07) | -0.54 (0.19) |
| edge_1c | 76.7 | 1789 | 10,528 | -173.19 | -170.85 | -17.67 | 12,480 | 220.13 | -0.17 (0.07) | -0.14 (0.10) | -0.31 (0.25) |
| day_week | 76.7 | 2428 | 14,285 | -189.76 | -187.65 | -54.18 | 15,729 | 224.56 | -0.32 (0.05) | -0.33 (0.08) | -0.42 (0.24) |
| safe_fast | 75.7 | 894 | 4,721 | +11.86 | +14.43 | -20.03 | 4,665 | 21.36 | -0.09 (0.07) | +0.07 (0.09) | +0.10 (0.21) |
| safe_now | 75.7 | 557 | 3,054 | -5.82 | -3.49 | +12.66 | 3,881 | 44.70 | +0.01 (0.09) | +0.02 (0.11) | -0.16 (0.24) |
