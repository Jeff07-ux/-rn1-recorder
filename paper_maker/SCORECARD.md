# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122500 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 59.7 | 2143 | 13,101 | -226.32 | -223.40 | -23.66 | 15,889 | 246.21 | -0.21 (0.05) | -0.27 (0.08) | -0.43 (0.19) |
| slow_5s | 59.7 | 2137 | 13,126 | -306.25 | -303.49 | +64.37 | 88,441 | 307.95 | -0.33 (0.05) | -0.35 (0.07) | -0.58 (0.20) |
| edge_1c | 59.7 | 1386 | 8,312 | -175.37 | -172.71 | -25.65 | 12,480 | 180.69 | -0.24 (0.08) | -0.25 (0.11) | -0.49 (0.29) |
| day_week | 59.7 | 1806 | 10,953 | -178.50 | -175.60 | -37.04 | 15,729 | 191.55 | -0.39 (0.06) | -0.43 (0.09) | -0.54 (0.29) |
| safe_fast | 58.8 | 648 | 3,465 | -6.66 | -3.69 | -24.84 | 4,665 | 21.36 | -0.05 (0.07) | +0.07 (0.10) | +0.06 (0.24) |
| safe_now | 58.8 | 283 | 1,654 | -15.61 | -13.94 | +10.07 | 3,881 | 44.70 | -0.06 (0.11) | -0.09 (0.15) | -0.54 (0.29) |
