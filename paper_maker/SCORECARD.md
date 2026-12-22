# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122213 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 1.0 | 17 | 106 | -0.56 | +0.08 | -0.09 | 451 | 0.56 | -0.01 (0.20) | -0.13 (0.22) | +0.39 (0.28) |
| slow_5s | 1.0 | 16 | 91 | -0.82 | -0.25 | -0.30 | 509 | 0.82 | -0.04 (0.21) | -0.28 (0.24) | +0.31 (0.24) |
| edge_1c | 1.0 | 0 | 0 | +0.00 | +0.00 | +0.00 | 0 | 0.00 | - | - | - |
| day_week | 1.0 | 6 | 12 | -0.64 | -0.25 | -0.63 | 455 | 0.64 | -0.46 (0.51) | -0.70 (0.45) | +0.45 (0.63) |
