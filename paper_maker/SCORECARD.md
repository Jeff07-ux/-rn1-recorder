# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122216 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 4.0 | 85 | 579 | -19.34 | -17.28 | -10.50 | 1,810 | 19.34 | -0.53 (0.21) | -0.56 (0.24) | +0.19 (0.44) |
| slow_5s | 4.0 | 92 | 603 | -8.47 | -7.25 | -9.85 | 1,471 | 8.47 | -0.61 (0.20) | -0.38 (0.21) | -0.64 (0.82) |
| edge_1c | 4.0 | 37 | 227 | -11.64 | -10.47 | -6.93 | 1,187 | 11.64 | -0.92 (0.38) | -0.02 (0.46) | -1.09 (0.92) |
| day_week | 4.0 | 53 | 356 | -19.97 | -18.40 | -11.41 | 1,917 | 19.97 | -0.92 (0.28) | -0.92 (0.33) | +0.17 (0.71) |
| safe_fast | 3.0 | 23 | 140 | -3.96 | -3.22 | -3.68 | 560 | 3.96 | -0.56 (0.36) | +0.17 (0.55) | -0.30 (1.18) |
| safe_now | 3.0 | 26 | 161 | -4.43 | -3.58 | -3.75 | 576 | 4.43 | -0.48 (0.37) | +0.21 (0.51) | -0.08 (0.67) |
