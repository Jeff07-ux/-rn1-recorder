# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122317 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 28.9 | 1070 | 6,818 | -175.18 | -171.65 | -5.99 | 15,889 | 183.87 | -0.18 (0.06) | -0.33 (0.12) | -0.15 (0.17) |
| slow_5s | 28.9 | 1121 | 6,969 | -200.59 | -197.24 | +101.27 | 88,441 | 211.74 | -0.28 (0.06) | -0.35 (0.09) | -0.46 (0.20) |
| edge_1c | 28.9 | 668 | 3,997 | -115.91 | -111.79 | -24.44 | 12,480 | 115.91 | -0.13 (0.09) | -0.28 (0.15) | +0.03 (0.32) |
| day_week | 28.9 | 838 | 5,232 | -131.48 | -129.03 | -2.59 | 15,729 | 141.64 | -0.31 (0.09) | -0.46 (0.15) | -0.13 (0.36) |
| safe_fast | 27.9 | 239 | 1,243 | -14.68 | -12.97 | -26.70 | 4,665 | 16.61 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 27.9 | 226 | 1,356 | -35.19 | -32.00 | +2.03 | 3,881 | 44.70 | -0.06 (0.11) | -0.09 (0.17) | -0.45 (0.33) |
