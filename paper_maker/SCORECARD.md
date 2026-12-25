# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122501 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 60.7 | 2168 | 13,322 | -221.99 | -219.40 | -23.66 | 15,889 | 246.21 | -0.21 (0.05) | -0.25 (0.08) | -0.41 (0.18) |
| slow_5s | 60.7 | 2156 | 13,247 | -305.69 | -303.31 | +62.66 | 88,441 | 307.95 | -0.33 (0.05) | -0.35 (0.07) | -0.57 (0.20) |
| edge_1c | 60.7 | 1409 | 8,500 | -171.16 | -168.51 | -23.11 | 12,480 | 180.69 | -0.22 (0.08) | -0.22 (0.11) | -0.45 (0.29) |
| day_week | 60.7 | 1822 | 11,070 | -172.36 | -170.06 | -38.03 | 15,729 | 191.55 | -0.38 (0.06) | -0.40 (0.09) | -0.54 (0.29) |
| safe_fast | 59.8 | 660 | 3,539 | -4.97 | -2.14 | -24.52 | 4,665 | 21.36 | -0.04 (0.07) | +0.10 (0.10) | +0.07 (0.24) |
| safe_now | 59.8 | 292 | 1,723 | -12.69 | -10.85 | +11.44 | 3,881 | 44.70 | -0.06 (0.10) | -0.07 (0.14) | -0.52 (0.28) |
