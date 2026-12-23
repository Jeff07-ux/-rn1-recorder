# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122304 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 15.9 | 819 | 5,060 | -158.17 | -155.49 | -7.38 | 15,889 | 160.49 | -0.21 (0.08) | -0.40 (0.15) | -0.06 (0.20) |
| slow_5s | 15.9 | 789 | 4,829 | -188.19 | -185.65 | +116.40 | 88,441 | 191.79 | -0.27 (0.07) | -0.38 (0.11) | -0.43 (0.25) |
| edge_1c | 15.9 | 476 | 2,705 | -100.96 | -99.31 | -35.78 | 12,480 | 102.97 | -0.18 (0.12) | -0.31 (0.20) | +0.28 (0.39) |
| day_week | 15.9 | 583 | 3,482 | -132.87 | -131.40 | -3.39 | 15,729 | 137.07 | -0.32 (0.11) | -0.53 (0.20) | +0.15 (0.46) |
| safe_fast | 14.9 | 239 | 1,243 | -4.31 | -2.73 | -16.77 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 14.9 | 97 | 550 | -38.90 | -38.03 | -8.20 | 3,881 | 44.70 | -0.19 (0.19) | -0.13 (0.33) | -0.36 (0.36) |
