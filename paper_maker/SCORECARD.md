# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122414 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 49.8 | 1440 | 8,849 | -214.00 | -210.27 | -21.72 | 15,889 | 218.38 | -0.20 (0.05) | -0.32 (0.10) | -0.23 (0.15) |
| slow_5s | 49.8 | 1554 | 9,495 | -261.06 | -257.41 | +87.81 | 88,441 | 268.02 | -0.28 (0.05) | -0.28 (0.07) | -0.42 (0.16) |
| edge_1c | 49.8 | 972 | 5,793 | -155.04 | -151.22 | -24.73 | 12,480 | 155.04 | -0.17 (0.08) | -0.26 (0.13) | -0.11 (0.29) |
| day_week | 49.8 | 1254 | 7,632 | -169.91 | -166.49 | -23.47 | 15,729 | 179.27 | -0.31 (0.07) | -0.45 (0.11) | -0.20 (0.27) |
| safe_fast | 48.8 | 392 | 2,290 | -15.12 | -11.90 | -28.35 | 4,665 | 21.36 | -0.12 (0.09) | -0.07 (0.12) | +0.12 (0.28) |
| safe_now | 48.8 | 275 | 1,594 | -17.34 | -15.80 | +6.31 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
