# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122421 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 56.8 | 1986 | 12,086 | -233.36 | -229.70 | -27.41 | 15,889 | 246.21 | -0.22 (0.05) | -0.26 (0.09) | -0.27 (0.14) |
| slow_5s | 56.8 | 1979 | 12,062 | -300.61 | -297.58 | +65.96 | 88,441 | 307.95 | -0.34 (0.05) | -0.33 (0.07) | -0.43 (0.16) |
| edge_1c | 56.8 | 1317 | 7,903 | -158.71 | -156.05 | -24.55 | 12,480 | 180.69 | -0.25 (0.08) | -0.23 (0.11) | -0.27 (0.25) |
| day_week | 56.8 | 1694 | 10,188 | -189.32 | -186.16 | -42.92 | 15,729 | 191.55 | -0.39 (0.07) | -0.41 (0.10) | -0.31 (0.25) |
| safe_fast | 55.8 | 594 | 3,223 | -5.15 | -2.24 | -23.75 | 4,665 | 21.36 | -0.05 (0.08) | +0.06 (0.11) | +0.12 (0.25) |
| safe_now | 55.8 | 275 | 1,594 | -22.13 | -20.86 | +7.86 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
