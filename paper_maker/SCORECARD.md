# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122313 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 24.9 | 959 | 6,006 | -165.38 | -161.76 | -8.04 | 15,889 | 165.38 | -0.20 (0.07) | -0.35 (0.13) | -0.03 (0.17) |
| slow_5s | 24.9 | 956 | 5,894 | -196.36 | -192.25 | +106.97 | 88,441 | 201.16 | -0.31 (0.06) | -0.40 (0.10) | -0.43 (0.22) |
| edge_1c | 24.9 | 575 | 3,440 | -103.12 | -99.18 | -33.76 | 12,480 | 108.46 | -0.14 (0.10) | -0.25 (0.17) | +0.32 (0.33) |
| day_week | 24.9 | 700 | 4,351 | -131.90 | -128.87 | -5.76 | 15,729 | 141.64 | -0.30 (0.10) | -0.47 (0.17) | +0.18 (0.38) |
| safe_fast | 23.9 | 239 | 1,243 | -6.56 | -4.57 | -19.41 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 23.9 | 157 | 939 | -38.88 | -36.44 | -5.23 | 3,881 | 44.70 | -0.11 (0.15) | -0.10 (0.24) | -0.21 (0.31) |
