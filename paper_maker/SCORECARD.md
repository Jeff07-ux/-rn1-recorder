# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122319 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 30.9 | 1112 | 6,954 | -182.28 | -178.51 | -10.89 | 15,889 | 183.87 | -0.17 (0.06) | -0.32 (0.12) | -0.15 (0.17) |
| slow_5s | 30.9 | 1156 | 7,135 | -207.25 | -203.19 | +97.38 | 88,441 | 211.74 | -0.27 (0.06) | -0.34 (0.09) | -0.45 (0.19) |
| edge_1c | 30.9 | 692 | 4,075 | -114.24 | -110.03 | -22.18 | 12,480 | 115.91 | -0.11 (0.09) | -0.26 (0.15) | +0.03 (0.31) |
| day_week | 30.9 | 879 | 5,363 | -138.18 | -134.66 | -5.94 | 15,729 | 141.64 | -0.28 (0.08) | -0.44 (0.14) | -0.13 (0.35) |
| safe_fast | 29.9 | 239 | 1,243 | -16.83 | -15.09 | -28.40 | 4,665 | 18.76 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 29.9 | 240 | 1,437 | -31.82 | -28.67 | +4.74 | 3,881 | 44.70 | -0.02 (0.11) | -0.06 (0.16) | -0.44 (0.31) |
