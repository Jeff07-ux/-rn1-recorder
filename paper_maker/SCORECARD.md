# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122423 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 58.7 | 2105 | 12,827 | -227.85 | -223.86 | -24.58 | 15,889 | 246.21 | -0.22 (0.05) | -0.28 (0.08) | -0.45 (0.19) |
| slow_5s | 58.7 | 2092 | 12,772 | -307.51 | -304.00 | +63.68 | 88,441 | 307.95 | -0.34 (0.05) | -0.37 (0.07) | -0.60 (0.21) |
| edge_1c | 58.7 | 1375 | 8,234 | -174.98 | -171.40 | -26.50 | 12,480 | 180.69 | -0.25 (0.08) | -0.26 (0.11) | -0.50 (0.29) |
| day_week | 58.7 | 1779 | 10,730 | -181.81 | -177.51 | -38.63 | 15,729 | 191.55 | -0.40 (0.06) | -0.44 (0.09) | -0.57 (0.30) |
| safe_fast | 57.8 | 641 | 3,417 | -7.66 | -3.72 | -24.84 | 4,665 | 21.36 | -0.06 (0.08) | +0.06 (0.10) | +0.04 (0.25) |
| safe_now | 57.8 | 275 | 1,594 | -18.07 | -16.10 | +9.02 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
