# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122312 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 23.9 | 927 | 5,839 | -158.12 | -155.10 | -7.07 | 15,889 | 163.73 | -0.19 (0.07) | -0.35 (0.14) | -0.05 (0.18) |
| slow_5s | 23.9 | 914 | 5,659 | -192.75 | -189.15 | +113.28 | 88,441 | 201.16 | -0.26 (0.06) | -0.35 (0.10) | -0.39 (0.22) |
| edge_1c | 23.9 | 543 | 3,285 | -97.14 | -93.56 | -30.60 | 12,480 | 108.46 | -0.13 (0.11) | -0.23 (0.17) | +0.32 (0.35) |
| day_week | 23.9 | 670 | 4,193 | -127.25 | -124.12 | -0.86 | 15,729 | 141.64 | -0.27 (0.10) | -0.45 (0.18) | +0.22 (0.39) |
| safe_fast | 22.9 | 239 | 1,243 | -6.69 | -4.74 | -18.44 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 22.9 | 139 | 845 | -40.12 | -37.53 | -5.44 | 3,881 | 44.70 | -0.07 (0.16) | -0.07 (0.26) | -0.23 (0.34) |
