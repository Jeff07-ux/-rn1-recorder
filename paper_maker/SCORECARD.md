# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122217 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 5.0 | 114 | 748 | -21.62 | -19.94 | -6.50 | 1,810 | 21.62 | -0.40 (0.18) | -0.43 (0.20) | +0.10 (0.37) |
| slow_5s | 5.0 | 139 | 850 | -8.04 | -6.39 | -8.08 | 1,471 | 8.47 | -0.53 (0.17) | -0.35 (0.17) | -0.55 (0.65) |
| edge_1c | 5.0 | 52 | 321 | -13.92 | -12.69 | -4.57 | 1,507 | 13.92 | -0.72 (0.30) | +0.07 (0.35) | -0.75 (0.80) |
| day_week | 5.0 | 78 | 499 | -24.40 | -23.34 | -8.01 | 1,917 | 24.40 | -0.67 (0.24) | -0.67 (0.27) | +0.00 (0.57) |
| safe_fast | 4.0 | 33 | 195 | -3.48 | -2.54 | -2.42 | 560 | 3.96 | -0.48 (0.31) | +0.16 (0.44) | -0.34 (0.89) |
| safe_now | 4.0 | 37 | 227 | -4.13 | -3.09 | -3.16 | 576 | 4.43 | -0.47 (0.29) | +0.12 (0.39) | -0.32 (0.57) |
