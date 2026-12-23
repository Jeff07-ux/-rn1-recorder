# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122305 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 16.9 | 839 | 5,240 | -157.25 | -153.97 | -7.33 | 15,889 | 160.49 | -0.21 (0.08) | -0.39 (0.15) | -0.05 (0.19) |
| slow_5s | 16.9 | 820 | 5,034 | -187.00 | -183.77 | +117.13 | 88,441 | 191.79 | -0.26 (0.06) | -0.36 (0.11) | -0.38 (0.24) |
| edge_1c | 16.9 | 487 | 2,842 | -98.65 | -96.55 | -35.47 | 12,480 | 102.97 | -0.15 (0.12) | -0.28 (0.19) | +0.30 (0.38) |
| day_week | 16.9 | 605 | 3,704 | -130.11 | -128.20 | -2.22 | 15,729 | 137.07 | -0.29 (0.11) | -0.49 (0.19) | +0.21 (0.43) |
| safe_fast | 15.9 | 239 | 1,243 | -4.25 | -2.65 | -16.86 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 15.9 | 105 | 592 | -37.77 | -36.99 | -7.23 | 3,881 | 44.70 | -0.11 (0.19) | -0.06 (0.32) | -0.23 (0.34) |
