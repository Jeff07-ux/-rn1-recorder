# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122419 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 54.8 | 1924 | 11,714 | -230.04 | -227.06 | -26.07 | 15,889 | 246.21 | -0.22 (0.05) | -0.27 (0.09) | -0.31 (0.15) |
| slow_5s | 54.8 | 1937 | 11,795 | -296.61 | -293.17 | +68.14 | 88,441 | 307.95 | -0.33 (0.05) | -0.34 (0.07) | -0.45 (0.17) |
| edge_1c | 54.8 | 1292 | 7,738 | -160.93 | -158.08 | -23.69 | 12,480 | 180.69 | -0.24 (0.08) | -0.24 (0.12) | -0.28 (0.26) |
| day_week | 54.8 | 1651 | 9,945 | -191.01 | -188.23 | -40.03 | 15,729 | 191.55 | -0.39 (0.07) | -0.42 (0.10) | -0.34 (0.26) |
| safe_fast | 53.8 | 575 | 3,154 | -8.79 | -5.66 | -25.19 | 4,665 | 21.36 | -0.05 (0.08) | +0.06 (0.11) | +0.12 (0.26) |
| safe_now | 53.8 | 275 | 1,594 | -22.25 | -21.02 | +10.30 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
