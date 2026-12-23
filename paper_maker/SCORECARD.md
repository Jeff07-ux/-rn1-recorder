# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122315 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 26.9 | 1017 | 6,393 | -183.87 | -180.35 | -6.32 | 15,889 | 183.87 | -0.19 (0.06) | -0.36 (0.13) | -0.20 (0.18) |
| slow_5s | 26.9 | 1045 | 6,419 | -211.50 | -207.76 | +103.93 | 88,441 | 211.74 | -0.30 (0.06) | -0.38 (0.09) | -0.53 (0.21) |
| edge_1c | 26.9 | 619 | 3,742 | -115.37 | -110.81 | -25.21 | 12,480 | 115.37 | -0.16 (0.10) | -0.29 (0.16) | +0.05 (0.35) |
| day_week | 26.9 | 769 | 4,789 | -140.72 | -137.92 | -2.87 | 15,729 | 141.64 | -0.32 (0.09) | -0.50 (0.16) | -0.19 (0.40) |
| safe_fast | 25.9 | 239 | 1,243 | -9.31 | -7.08 | -22.78 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 25.9 | 189 | 1,136 | -37.87 | -34.51 | +0.68 | 3,881 | 44.70 | -0.04 (0.13) | -0.05 (0.20) | -0.51 (0.40) |
