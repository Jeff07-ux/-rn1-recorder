# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122300 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 12.0 | 739 | 4,586 | -150.18 | -147.12 | -7.69 | 15,889 | 156.97 | -0.25 (0.09) | -0.45 (0.17) | -0.05 (0.22) |
| slow_5s | 12.0 | 732 | 4,493 | -181.50 | -178.91 | +121.32 | 88,441 | 191.79 | -0.28 (0.07) | -0.41 (0.12) | -0.48 (0.27) |
| edge_1c | 12.0 | 443 | 2,572 | -92.20 | -89.90 | -36.82 | 12,480 | 94.41 | -0.19 (0.13) | -0.34 (0.21) | +0.36 (0.41) |
| day_week | 12.0 | 551 | 3,325 | -130.61 | -128.58 | -3.63 | 15,729 | 137.07 | -0.34 (0.12) | -0.56 (0.21) | +0.20 (0.48) |
| safe_fast | 11.0 | 222 | 1,180 | +1.39 | +3.10 | -13.13 | 4,665 | 14.04 | -0.13 (0.14) | +0.03 (0.18) | +0.22 (0.43) |
| safe_now | 11.0 | 72 | 487 | -40.98 | -39.93 | -10.07 | 3,881 | 44.70 | -0.34 (0.22) | -0.25 (0.40) | -0.47 (0.40) |
