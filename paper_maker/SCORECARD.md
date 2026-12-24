# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122405 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 40.8 | 1270 | 7,762 | -209.44 | -206.41 | -22.65 | 15,889 | 209.44 | -0.20 (0.06) | -0.35 (0.11) | -0.18 (0.16) |
| slow_5s | 40.8 | 1314 | 8,015 | -249.94 | -247.07 | +81.61 | 88,441 | 249.94 | -0.30 (0.05) | -0.35 (0.08) | -0.48 (0.18) |
| edge_1c | 40.8 | 813 | 4,735 | -138.05 | -134.18 | -30.76 | 12,480 | 138.05 | -0.18 (0.09) | -0.37 (0.15) | -0.07 (0.34) |
| day_week | 40.8 | 1020 | 6,171 | -165.85 | -162.82 | -21.88 | 15,729 | 165.85 | -0.34 (0.08) | -0.53 (0.14) | -0.16 (0.32) |
| safe_fast | 39.8 | 281 | 1,526 | -19.25 | -16.31 | -30.57 | 4,665 | 21.36 | -0.15 (0.12) | -0.02 (0.16) | +0.18 (0.39) |
| safe_now | 39.8 | 275 | 1,594 | -28.54 | -26.89 | +4.95 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
