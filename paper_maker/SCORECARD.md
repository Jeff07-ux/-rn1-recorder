# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122512 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 71.7 | 2576 | 15,588 | -219.60 | -216.07 | -36.08 | 15,889 | 246.21 | -0.21 (0.04) | -0.21 (0.07) | -0.34 (0.17) |
| slow_5s | 71.7 | 2304 | 14,020 | -332.72 | -330.28 | +62.21 | 88,441 | 336.68 | -0.31 (0.05) | -0.34 (0.07) | -0.53 (0.19) |
| edge_1c | 71.7 | 1680 | 9,996 | -213.48 | -210.22 | -19.79 | 12,480 | 220.13 | -0.19 (0.07) | -0.17 (0.10) | -0.40 (0.26) |
| day_week | 71.7 | 2229 | 13,283 | -214.49 | -211.21 | -49.92 | 15,729 | 224.56 | -0.35 (0.06) | -0.35 (0.08) | -0.45 (0.26) |
| safe_fast | 70.7 | 839 | 4,442 | +2.39 | +5.45 | -21.13 | 4,665 | 21.36 | -0.07 (0.07) | +0.10 (0.09) | +0.13 (0.21) |
| safe_now | 70.7 | 490 | 2,785 | -11.46 | -8.58 | +9.68 | 3,881 | 44.70 | -0.03 (0.09) | -0.04 (0.11) | -0.29 (0.23) |
