# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122408 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 43.8 | 1368 | 8,390 | -215.96 | -213.42 | -19.37 | 15,889 | 215.96 | -0.20 (0.06) | -0.35 (0.11) | -0.21 (0.15) |
| slow_5s | 43.8 | 1400 | 8,579 | -264.27 | -261.20 | +85.61 | 88,441 | 264.27 | -0.29 (0.05) | -0.34 (0.08) | -0.51 (0.17) |
| edge_1c | 43.8 | 873 | 5,172 | -142.29 | -138.37 | -17.32 | 12,480 | 142.29 | -0.16 (0.09) | -0.31 (0.14) | -0.09 (0.31) |
| day_week | 43.8 | 1126 | 6,821 | -174.82 | -171.49 | -16.97 | 15,729 | 174.82 | -0.32 (0.07) | -0.50 (0.13) | -0.23 (0.30) |
| safe_fast | 42.8 | 325 | 1,867 | -14.54 | -11.42 | -26.57 | 4,665 | 21.36 | -0.15 (0.11) | -0.02 (0.14) | +0.17 (0.32) |
| safe_now | 42.8 | 275 | 1,594 | -21.97 | -20.04 | +6.56 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
