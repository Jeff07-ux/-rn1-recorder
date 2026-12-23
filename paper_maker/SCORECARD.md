# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122321 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 32.9 | 1147 | 7,182 | -177.37 | -174.84 | -11.20 | 15,889 | 183.87 | -0.17 (0.06) | -0.31 (0.12) | -0.15 (0.16) |
| slow_5s | 32.9 | 1193 | 7,415 | -197.93 | -195.55 | +98.74 | 88,441 | 211.74 | -0.27 (0.06) | -0.34 (0.09) | -0.43 (0.19) |
| edge_1c | 32.9 | 708 | 4,159 | -106.89 | -104.00 | -19.68 | 12,480 | 115.91 | -0.11 (0.09) | -0.25 (0.15) | +0.05 (0.31) |
| day_week | 32.9 | 902 | 5,532 | -133.53 | -131.31 | -5.68 | 15,729 | 141.64 | -0.28 (0.08) | -0.45 (0.14) | -0.13 (0.34) |
| safe_fast | 31.9 | 239 | 1,243 | -15.88 | -14.24 | -27.42 | 4,665 | 18.76 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 31.9 | 253 | 1,509 | -28.67 | -26.29 | +8.04 | 3,881 | 44.70 | -0.02 (0.10) | -0.05 (0.15) | -0.39 (0.30) |
