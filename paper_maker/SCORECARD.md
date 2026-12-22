# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122214 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 2.0 | 35 | 231 | -6.23 | -5.29 | -1.28 | 1,466 | 6.23 | -0.44 (0.42) | -0.55 (0.44) | -0.15 (0.42) |
| slow_5s | 2.0 | 32 | 224 | -5.27 | -4.48 | -2.22 | 1,427 | 5.27 | -0.45 (0.32) | -0.52 (0.33) | -0.60 (0.48) |
| edge_1c | 2.0 | 11 | 83 | -4.21 | -3.80 | -1.74 | 1,159 | 4.21 | -1.16 (0.74) | -0.82 (0.96) | -1.61 (0.60) |
| day_week | 2.0 | 18 | 102 | -6.88 | -6.19 | -2.28 | 1,366 | 6.88 | -1.11 (0.67) | -1.24 (0.67) | -0.68 (0.65) |
| safe_fast | 1.0 | 3 | 31 | -1.08 | -0.84 | +0.18 | 337 | 1.52 | +0.42 (1.23) | +1.58 (2.31) | -1.12 (0.07) |
| safe_now | 1.0 | 5 | 31 | -1.28 | -1.04 | -0.06 | 337 | 1.72 | +0.10 (0.97) | +0.85 (1.71) | -1.44 (0.18) |
