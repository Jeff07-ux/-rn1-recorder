# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122422 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 57.8 | 2076 | 12,612 | -226.70 | -223.17 | -22.40 | 15,889 | 246.21 | -0.21 (0.05) | -0.27 (0.08) | -0.44 (0.19) |
| slow_5s | 57.8 | 2061 | 12,555 | -303.08 | -299.71 | +67.08 | 88,441 | 307.95 | -0.33 (0.05) | -0.36 (0.07) | -0.59 (0.21) |
| edge_1c | 57.8 | 1361 | 8,153 | -173.27 | -170.12 | -24.02 | 12,480 | 180.69 | -0.23 (0.08) | -0.25 (0.11) | -0.50 (0.30) |
| day_week | 57.8 | 1760 | 10,586 | -180.43 | -177.05 | -36.05 | 15,729 | 191.55 | -0.39 (0.06) | -0.43 (0.09) | -0.55 (0.30) |
| safe_fast | 56.8 | 626 | 3,341 | -8.35 | -4.80 | -25.08 | 4,665 | 21.36 | -0.04 (0.07) | +0.08 (0.10) | +0.04 (0.25) |
| safe_now | 56.8 | 275 | 1,594 | -17.69 | -16.01 | +9.88 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
