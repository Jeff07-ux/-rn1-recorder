# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122420 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 55.8 | 1954 | 11,901 | -234.16 | -230.19 | -26.57 | 15,889 | 246.21 | -0.22 (0.05) | -0.27 (0.09) | -0.30 (0.14) |
| slow_5s | 55.8 | 1959 | 11,963 | -299.29 | -295.71 | +67.99 | 88,441 | 307.95 | -0.34 (0.05) | -0.34 (0.07) | -0.44 (0.16) |
| edge_1c | 55.8 | 1308 | 7,844 | -159.19 | -156.12 | -24.03 | 12,480 | 180.69 | -0.25 (0.08) | -0.23 (0.11) | -0.28 (0.25) |
| day_week | 55.8 | 1670 | 10,055 | -188.10 | -184.39 | -40.77 | 15,729 | 191.55 | -0.40 (0.07) | -0.43 (0.10) | -0.33 (0.25) |
| safe_fast | 54.8 | 580 | 3,172 | -7.68 | -4.84 | -25.21 | 4,665 | 21.36 | -0.07 (0.08) | +0.05 (0.11) | +0.11 (0.26) |
| safe_now | 54.8 | 275 | 1,594 | -21.49 | -20.03 | +9.08 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
