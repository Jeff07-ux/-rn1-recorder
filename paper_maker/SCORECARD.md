# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122404 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 39.8 | 1217 | 7,487 | -195.00 | -192.26 | -21.47 | 15,889 | 195.00 | -0.20 (0.06) | -0.34 (0.11) | -0.19 (0.16) |
| slow_5s | 39.8 | 1270 | 7,769 | -226.33 | -223.93 | +84.35 | 88,441 | 226.33 | -0.29 (0.06) | -0.36 (0.08) | -0.46 (0.18) |
| edge_1c | 39.8 | 770 | 4,404 | -123.90 | -121.23 | -30.46 | 12,480 | 123.90 | -0.16 (0.09) | -0.31 (0.15) | -0.18 (0.34) |
| day_week | 39.8 | 963 | 5,780 | -150.88 | -148.58 | -17.67 | 15,729 | 150.88 | -0.31 (0.08) | -0.49 (0.14) | -0.21 (0.33) |
| safe_fast | 38.8 | 256 | 1,335 | -19.00 | -16.94 | -28.65 | 4,665 | 21.21 | -0.11 (0.13) | +0.02 (0.17) | +0.14 (0.39) |
| safe_now | 38.8 | 275 | 1,594 | -32.11 | -30.22 | +5.02 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
