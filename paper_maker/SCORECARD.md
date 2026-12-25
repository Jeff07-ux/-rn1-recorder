# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122506 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 65.7 | 2310 | 14,084 | -230.52 | -226.86 | -26.27 | 15,889 | 246.21 | -0.20 (0.04) | -0.24 (0.08) | -0.41 (0.18) |
| slow_5s | 65.7 | 2242 | 13,689 | -319.37 | -317.05 | +57.71 | 88,441 | 319.37 | -0.31 (0.05) | -0.34 (0.07) | -0.56 (0.20) |
| edge_1c | 65.7 | 1492 | 9,019 | -177.68 | -173.09 | -17.93 | 12,480 | 180.69 | -0.20 (0.07) | -0.20 (0.11) | -0.45 (0.27) |
| day_week | 65.7 | 1950 | 11,849 | -187.02 | -182.83 | -37.94 | 15,729 | 191.55 | -0.35 (0.06) | -0.37 (0.09) | -0.53 (0.28) |
| safe_fast | 64.7 | 705 | 3,797 | -1.10 | +1.78 | -20.07 | 4,665 | 21.36 | -0.02 (0.07) | +0.11 (0.09) | +0.09 (0.23) |
| safe_now | 64.7 | 338 | 1,967 | -8.71 | -6.23 | +15.87 | 3,881 | 44.70 | +0.01 (0.09) | -0.03 (0.13) | -0.42 (0.26) |
