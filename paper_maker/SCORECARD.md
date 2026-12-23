# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122308 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 19.9 | 873 | 5,488 | -157.35 | -154.42 | -7.98 | 15,889 | 163.73 | -0.20 (0.07) | -0.37 (0.15) | -0.04 (0.19) |
| slow_5s | 19.9 | 877 | 5,418 | -190.02 | -186.98 | +114.24 | 88,441 | 201.16 | -0.25 (0.06) | -0.35 (0.10) | -0.37 (0.23) |
| edge_1c | 19.9 | 515 | 3,085 | -99.30 | -96.34 | -35.09 | 12,480 | 108.46 | -0.15 (0.11) | -0.26 (0.18) | +0.33 (0.36) |
| day_week | 19.9 | 640 | 3,951 | -129.43 | -126.67 | -2.86 | 15,729 | 141.64 | -0.29 (0.10) | -0.47 (0.18) | +0.22 (0.41) |
| safe_fast | 18.9 | 239 | 1,243 | -4.80 | -3.30 | -17.09 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 18.9 | 121 | 723 | -38.15 | -36.50 | -5.59 | 3,881 | 44.70 | -0.07 (0.17) | -0.02 (0.29) | -0.18 (0.31) |
