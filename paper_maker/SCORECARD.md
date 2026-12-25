# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122515 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 74.7 | 2686 | 16,156 | -223.72 | -219.93 | -42.79 | 15,889 | 246.21 | -0.21 (0.04) | -0.21 (0.07) | -0.33 (0.17) |
| slow_5s | 74.7 | 2325 | 14,119 | -338.22 | -335.82 | +62.52 | 88,441 | 338.22 | -0.31 (0.05) | -0.34 (0.07) | -0.54 (0.19) |
| edge_1c | 74.7 | 1760 | 10,394 | -185.53 | -182.30 | -20.67 | 12,480 | 220.13 | -0.18 (0.07) | -0.15 (0.10) | -0.32 (0.25) |
| day_week | 74.7 | 2383 | 14,086 | -203.28 | -200.43 | -57.31 | 15,729 | 224.56 | -0.33 (0.05) | -0.34 (0.08) | -0.42 (0.24) |
| safe_fast | 73.7 | 884 | 4,700 | +9.24 | +13.31 | -20.79 | 4,665 | 21.36 | -0.09 (0.07) | +0.06 (0.09) | +0.10 (0.22) |
| safe_now | 73.7 | 548 | 3,032 | -8.32 | -4.56 | +11.84 | 3,881 | 44.70 | +0.01 (0.09) | +0.01 (0.11) | -0.15 (0.24) |
