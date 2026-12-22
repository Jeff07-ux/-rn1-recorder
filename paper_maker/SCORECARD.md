# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122215 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 3.0 | 65 | 454 | -8.92 | -7.18 | -6.18 | 1,466 | 8.92 | -0.62 (0.26) | -0.70 (0.30) | +0.33 (0.51) |
| slow_5s | 3.0 | 61 | 397 | -5.58 | -4.56 | -6.96 | 1,441 | 5.58 | -0.61 (0.23) | -0.40 (0.29) | +0.03 (0.50) |
| edge_1c | 3.0 | 27 | 158 | -7.09 | -6.39 | -5.15 | 1,159 | 7.09 | -1.04 (0.50) | -0.45 (0.59) | -0.78 (0.66) |
| day_week | 3.0 | 43 | 280 | -9.35 | -7.90 | -7.20 | 1,366 | 9.35 | -1.06 (0.32) | -1.13 (0.37) | +0.34 (0.77) |
| safe_fast | 2.0 | 16 | 109 | -0.55 | -0.26 | -2.31 | 560 | 1.52 | -0.55 (0.45) | +0.43 (0.76) | +0.71 (0.58) |
| safe_now | 2.0 | 20 | 130 | -1.94 | -1.42 | -2.91 | 576 | 1.94 | -0.57 (0.48) | +0.28 (0.68) | +0.22 (0.57) |
