# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122323 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 34.9 | 1183 | 7,370 | -186.42 | -182.84 | -15.30 | 15,889 | 186.42 | -0.19 (0.06) | -0.33 (0.11) | -0.17 (0.16) |
| slow_5s | 34.9 | 1226 | 7,576 | -210.11 | -207.21 | +93.80 | 88,441 | 211.74 | -0.29 (0.06) | -0.36 (0.09) | -0.47 (0.19) |
| edge_1c | 34.9 | 738 | 4,296 | -114.04 | -110.06 | -25.60 | 12,480 | 115.91 | -0.15 (0.10) | -0.29 (0.15) | -0.13 (0.34) |
| day_week | 34.9 | 929 | 5,664 | -138.02 | -134.86 | -10.25 | 15,729 | 141.64 | -0.30 (0.08) | -0.48 (0.14) | -0.17 (0.34) |
| safe_fast | 33.9 | 239 | 1,243 | -18.11 | -15.63 | -28.16 | 4,665 | 20.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 33.9 | 266 | 1,558 | -30.90 | -28.52 | +6.59 | 3,881 | 44.70 | -0.03 (0.10) | -0.07 (0.15) | -0.43 (0.29) |
