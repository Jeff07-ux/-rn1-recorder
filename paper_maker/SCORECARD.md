# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122220 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 8.0 | 266 | 1,826 | -84.03 | -80.96 | +2.24 | 15,889 | 84.03 | -0.39 (0.17) | -0.59 (0.29) | -0.00 (0.35) |
| slow_5s | 8.0 | 310 | 1,964 | -77.91 | -74.08 | +139.11 | 88,441 | 77.91 | -0.31 (0.12) | -0.43 (0.17) | -0.52 (0.35) |
| edge_1c | 8.0 | 134 | 919 | -33.88 | -31.52 | -32.91 | 12,480 | 33.88 | -0.53 (0.27) | -0.59 (0.46) | -0.85 (0.54) |
| day_week | 8.0 | 178 | 1,242 | -78.23 | -75.97 | +2.62 | 15,729 | 78.23 | -0.61 (0.25) | -0.93 (0.42) | -0.25 (0.55) |
| safe_fast | 7.0 | 89 | 588 | -8.16 | -6.56 | -16.09 | 4,665 | 8.16 | -0.30 (0.21) | +0.07 (0.35) | +0.07 (0.51) |
| safe_now | 7.0 | 63 | 459 | -22.74 | -21.39 | -5.30 | 3,881 | 22.74 | -0.41 (0.23) | -0.38 (0.42) | -0.44 (0.43) |
