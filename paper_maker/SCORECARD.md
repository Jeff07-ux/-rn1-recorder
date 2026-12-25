# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122520 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 79.6 | 2705 | 16,295 | -222.72 | -219.80 | -46.21 | 15,889 | 246.21 | -0.21 (0.04) | -0.21 (0.07) | -0.31 (0.17) |
| slow_5s | 79.6 | 2335 | 14,179 | -343.08 | -341.15 | +59.39 | 88,441 | 343.21 | -0.31 (0.05) | -0.34 (0.07) | -0.53 (0.19) |
| edge_1c | 79.6 | 1819 | 10,678 | -169.09 | -165.21 | -22.94 | 12,480 | 220.13 | -0.17 (0.07) | -0.13 (0.09) | -0.23 (0.25) |
| day_week | 79.6 | 2468 | 14,458 | -191.51 | -188.34 | -63.96 | 15,729 | 224.56 | -0.32 (0.05) | -0.33 (0.08) | -0.37 (0.24) |
| safe_fast | 78.7 | 908 | 4,759 | +13.09 | +16.54 | -19.34 | 4,665 | 21.36 | -0.09 (0.07) | +0.06 (0.09) | +0.11 (0.21) |
| safe_now | 78.7 | 573 | 3,102 | -2.79 | -0.23 | +14.24 | 3,881 | 44.70 | +0.01 (0.08) | +0.02 (0.11) | -0.10 (0.23) |
