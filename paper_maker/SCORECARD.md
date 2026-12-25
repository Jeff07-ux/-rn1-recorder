# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122504 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 63.7 | 2235 | 13,682 | -222.65 | -220.22 | -24.14 | 15,889 | 246.21 | -0.20 (0.04) | -0.23 (0.08) | -0.38 (0.18) |
| slow_5s | 63.7 | 2216 | 13,552 | -315.22 | -313.36 | +58.21 | 88,441 | 315.76 | -0.32 (0.05) | -0.34 (0.07) | -0.55 (0.20) |
| edge_1c | 63.7 | 1443 | 8,696 | -165.05 | -163.13 | -20.95 | 12,480 | 180.69 | -0.21 (0.08) | -0.20 (0.11) | -0.42 (0.28) |
| day_week | 63.7 | 1871 | 11,392 | -178.77 | -176.61 | -37.19 | 15,729 | 191.55 | -0.36 (0.06) | -0.38 (0.09) | -0.51 (0.29) |
| safe_fast | 62.7 | 678 | 3,646 | -1.09 | +1.21 | -21.88 | 4,665 | 21.36 | -0.03 (0.07) | +0.12 (0.10) | +0.09 (0.23) |
| safe_now | 62.7 | 305 | 1,768 | -11.18 | -9.49 | +12.69 | 3,881 | 44.70 | -0.04 (0.10) | -0.05 (0.14) | -0.46 (0.28) |
