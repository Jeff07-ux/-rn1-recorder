# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122516 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 75.7 | 2705 | 16,295 | -218.26 | -214.95 | -41.49 | 15,889 | 246.21 | -0.21 (0.04) | -0.21 (0.07) | -0.31 (0.17) |
| slow_5s | 75.7 | 2331 | 14,174 | -337.81 | -335.71 | +63.65 | 88,441 | 338.22 | -0.31 (0.05) | -0.34 (0.07) | -0.54 (0.19) |
| edge_1c | 75.7 | 1781 | 10,505 | -183.46 | -179.95 | -18.22 | 12,480 | 220.13 | -0.17 (0.07) | -0.14 (0.10) | -0.32 (0.25) |
| day_week | 75.7 | 2416 | 14,241 | -197.00 | -194.32 | -54.76 | 15,729 | 224.56 | -0.32 (0.05) | -0.33 (0.08) | -0.42 (0.24) |
| safe_fast | 74.7 | 891 | 4,718 | +10.45 | +13.98 | -20.10 | 4,665 | 21.36 | -0.09 (0.07) | +0.07 (0.09) | +0.10 (0.21) |
| safe_now | 74.7 | 557 | 3,054 | -7.72 | -4.77 | +12.41 | 3,881 | 44.70 | +0.01 (0.09) | +0.02 (0.11) | -0.16 (0.24) |
