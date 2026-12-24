# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122411 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 46.8 | 1368 | 8,390 | -214.86 | -212.24 | -17.58 | 15,889 | 217.63 | -0.20 (0.06) | -0.35 (0.11) | -0.21 (0.15) |
| slow_5s | 46.8 | 1424 | 8,722 | -259.01 | -256.23 | +90.85 | 88,441 | 268.02 | -0.29 (0.05) | -0.33 (0.08) | -0.50 (0.17) |
| edge_1c | 46.8 | 899 | 5,327 | -147.76 | -144.47 | -18.61 | 12,480 | 151.28 | -0.15 (0.08) | -0.31 (0.14) | -0.06 (0.31) |
| day_week | 46.8 | 1166 | 7,075 | -174.87 | -171.95 | -21.09 | 15,729 | 179.27 | -0.31 (0.07) | -0.49 (0.12) | -0.23 (0.29) |
| safe_fast | 45.8 | 342 | 1,962 | -12.33 | -9.33 | -27.80 | 4,665 | 21.36 | -0.15 (0.10) | -0.05 (0.14) | +0.13 (0.31) |
| safe_now | 45.8 | 275 | 1,594 | -24.34 | -22.82 | +3.76 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
