# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122302 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 13.9 | 779 | 4,783 | -160.49 | -156.53 | -7.16 | 15,889 | 160.49 | -0.22 (0.08) | -0.41 (0.16) | -0.04 (0.21) |
| slow_5s | 13.9 | 760 | 4,667 | -187.77 | -183.97 | +118.65 | 88,441 | 191.79 | -0.28 (0.07) | -0.40 (0.12) | -0.45 (0.26) |
| edge_1c | 13.9 | 465 | 2,655 | -102.97 | -100.16 | -35.73 | 12,480 | 102.97 | -0.18 (0.12) | -0.31 (0.20) | +0.32 (0.40) |
| day_week | 13.9 | 569 | 3,376 | -136.01 | -133.22 | -2.99 | 15,729 | 137.07 | -0.32 (0.12) | -0.53 (0.21) | +0.19 (0.46) |
| safe_fast | 12.9 | 234 | 1,217 | -4.52 | -1.64 | -15.66 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.18) | +0.26 (0.41) |
| safe_now | 12.9 | 89 | 521 | -41.53 | -40.09 | -9.67 | 3,881 | 44.70 | -0.22 (0.20) | -0.11 (0.36) | -0.38 (0.38) |
