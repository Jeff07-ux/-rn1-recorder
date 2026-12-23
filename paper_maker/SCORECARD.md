# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122309 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 20.9 | 896 | 5,655 | -159.26 | -156.18 | -7.62 | 15,889 | 163.73 | -0.20 (0.07) | -0.36 (0.14) | -0.02 (0.18) |
| slow_5s | 20.9 | 899 | 5,590 | -191.64 | -188.23 | +114.66 | 88,441 | 201.16 | -0.25 (0.06) | -0.34 (0.10) | -0.37 (0.22) |
| edge_1c | 20.9 | 519 | 3,112 | -99.93 | -96.77 | -33.88 | 12,480 | 108.46 | -0.14 (0.11) | -0.24 (0.18) | +0.35 (0.36) |
| day_week | 20.9 | 654 | 4,057 | -130.02 | -127.23 | -1.48 | 15,729 | 141.64 | -0.28 (0.10) | -0.45 (0.18) | +0.23 (0.40) |
| safe_fast | 19.9 | 239 | 1,243 | -6.36 | -4.45 | -18.36 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 19.9 | 122 | 726 | -37.81 | -36.23 | -4.79 | 3,881 | 44.70 | -0.07 (0.17) | -0.01 (0.29) | -0.16 (0.31) |
