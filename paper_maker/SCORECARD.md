# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122301 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 12.9 | 757 | 4,652 | -151.66 | -148.12 | -7.68 | 15,889 | 156.97 | -0.24 (0.09) | -0.43 (0.17) | -0.03 (0.21) |
| slow_5s | 12.9 | 746 | 4,556 | -182.47 | -179.50 | +119.67 | 88,441 | 191.79 | -0.28 (0.07) | -0.40 (0.12) | -0.45 (0.27) |
| edge_1c | 12.9 | 451 | 2,594 | -91.39 | -88.82 | -35.08 | 12,480 | 94.41 | -0.18 (0.13) | -0.31 (0.21) | +0.39 (0.40) |
| day_week | 12.9 | 563 | 3,345 | -128.04 | -125.48 | -2.54 | 15,729 | 137.07 | -0.32 (0.12) | -0.54 (0.21) | +0.21 (0.47) |
| safe_fast | 11.9 | 232 | 1,206 | +1.55 | +3.58 | -13.78 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.18) | +0.28 (0.42) |
| safe_now | 11.9 | 84 | 512 | -37.62 | -36.77 | -8.06 | 3,881 | 44.70 | -0.23 (0.20) | -0.12 (0.37) | -0.35 (0.39) |
