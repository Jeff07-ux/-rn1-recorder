# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122406 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 41.8 | 1318 | 8,061 | -204.78 | -202.01 | -21.58 | 15,889 | 209.44 | -0.21 (0.06) | -0.36 (0.11) | -0.19 (0.16) |
| slow_5s | 41.8 | 1352 | 8,246 | -245.18 | -242.68 | +82.23 | 88,441 | 249.94 | -0.30 (0.05) | -0.35 (0.08) | -0.50 (0.18) |
| edge_1c | 41.8 | 828 | 4,863 | -132.17 | -129.01 | -28.87 | 12,480 | 138.05 | -0.18 (0.09) | -0.37 (0.15) | -0.08 (0.33) |
| day_week | 41.8 | 1053 | 6,371 | -158.25 | -155.43 | -19.65 | 15,729 | 165.85 | -0.33 (0.08) | -0.54 (0.13) | -0.21 (0.32) |
| safe_fast | 40.8 | 290 | 1,585 | -17.09 | -14.80 | -28.62 | 4,665 | 21.36 | -0.15 (0.11) | -0.04 (0.16) | +0.27 (0.38) |
| safe_now | 40.8 | 275 | 1,594 | -28.68 | -27.21 | +5.56 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
