# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122219 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 7.0 | 151 | 1,022 | -34.94 | -33.10 | -16.23 | 3,521 | 34.94 | -0.64 (0.24) | -0.92 (0.40) | +0.05 (0.34) |
| slow_5s | 7.0 | 179 | 1,083 | -19.04 | -16.68 | -13.15 | 2,887 | 19.04 | -0.55 (0.15) | -0.51 (0.16) | -0.58 (0.56) |
| edge_1c | 7.0 | 81 | 513 | -18.32 | -16.79 | -8.88 | 3,360 | 18.32 | -1.00 (0.38) | -0.90 (0.66) | -0.66 (0.67) |
| day_week | 7.0 | 111 | 731 | -36.60 | -35.44 | -17.27 | 3,386 | 36.60 | -0.93 (0.31) | -1.29 (0.52) | -0.05 (0.49) |
| safe_fast | 6.0 | 39 | 232 | -6.88 | -6.24 | -3.16 | 746 | 6.88 | -0.44 (0.30) | -0.01 (0.48) | +0.06 (0.84) |
| safe_now | 6.0 | 44 | 279 | -6.67 | -5.45 | -4.72 | 637 | 7.12 | -0.69 (0.28) | -0.40 (0.40) | -0.48 (0.58) |
