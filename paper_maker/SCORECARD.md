# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122601 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 84.6 | 2790 | 16,734 | -226.10 | -223.84 | -42.22 | 15,889 | 246.21 | -0.20 (0.04) | -0.23 (0.07) | -0.32 (0.16) |
| slow_5s | 84.6 | 2352 | 14,236 | -348.66 | -346.99 | +61.88 | 88,441 | 348.66 | -0.31 (0.05) | -0.35 (0.07) | -0.55 (0.19) |
| edge_1c | 84.6 | 1909 | 11,185 | -186.61 | -184.45 | -10.55 | 12,480 | 220.13 | -0.15 (0.06) | -0.15 (0.09) | -0.19 (0.24) |
| day_week | 84.6 | 2635 | 15,300 | -209.93 | -208.02 | -63.12 | 15,729 | 224.56 | -0.32 (0.05) | -0.36 (0.08) | -0.39 (0.23) |
| safe_fast | 83.6 | 946 | 4,977 | +21.26 | +24.33 | -16.17 | 4,665 | 21.36 | -0.05 (0.07) | +0.08 (0.08) | +0.10 (0.21) |
| safe_now | 83.6 | 633 | 3,295 | -2.21 | -0.16 | +15.45 | 3,881 | 44.70 | +0.02 (0.08) | +0.02 (0.10) | -0.08 (0.22) |
