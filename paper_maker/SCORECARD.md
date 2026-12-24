# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122418 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 53.8 | 1892 | 11,548 | -228.09 | -224.72 | -25.51 | 15,889 | 246.21 | -0.22 (0.05) | -0.28 (0.09) | -0.31 (0.15) |
| slow_5s | 53.8 | 1913 | 11,628 | -290.52 | -287.25 | +70.38 | 88,441 | 307.95 | -0.33 (0.05) | -0.34 (0.08) | -0.45 (0.17) |
| edge_1c | 53.8 | 1274 | 7,648 | -161.61 | -158.75 | -24.71 | 12,480 | 180.69 | -0.24 (0.08) | -0.24 (0.12) | -0.28 (0.26) |
| day_week | 53.8 | 1630 | 9,850 | -185.48 | -182.21 | -40.27 | 15,729 | 191.55 | -0.39 (0.07) | -0.42 (0.10) | -0.34 (0.26) |
| safe_fast | 52.8 | 559 | 3,105 | -10.18 | -7.25 | -26.15 | 4,665 | 21.36 | -0.06 (0.08) | +0.06 (0.11) | +0.13 (0.27) |
| safe_now | 52.8 | 275 | 1,594 | -20.52 | -19.06 | +9.24 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
