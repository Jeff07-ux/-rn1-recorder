# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122314 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 25.9 | 994 | 6,288 | -175.43 | -171.59 | -7.54 | 15,889 | 175.43 | -0.19 (0.07) | -0.35 (0.13) | -0.11 (0.17) |
| slow_5s | 25.9 | 1002 | 6,214 | -211.74 | -207.81 | +105.02 | 88,441 | 211.74 | -0.30 (0.06) | -0.38 (0.10) | -0.48 (0.21) |
| edge_1c | 25.9 | 592 | 3,572 | -102.61 | -98.08 | -30.44 | 12,480 | 108.46 | -0.15 (0.10) | -0.27 (0.16) | +0.18 (0.34) |
| day_week | 25.9 | 740 | 4,620 | -132.50 | -129.43 | -5.10 | 15,729 | 141.64 | -0.31 (0.10) | -0.48 (0.16) | -0.05 (0.39) |
| safe_fast | 24.9 | 239 | 1,243 | -7.11 | -4.60 | -21.08 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 24.9 | 172 | 1,014 | -37.38 | -34.38 | -1.68 | 3,881 | 44.70 | -0.10 (0.14) | -0.11 (0.21) | -0.47 (0.36) |
