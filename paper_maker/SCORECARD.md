# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122413 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 48.8 | 1403 | 8,623 | -216.29 | -213.57 | -18.42 | 15,889 | 218.38 | -0.20 (0.05) | -0.34 (0.10) | -0.19 (0.15) |
| slow_5s | 48.8 | 1490 | 9,119 | -259.75 | -256.11 | +91.68 | 88,441 | 268.02 | -0.28 (0.05) | -0.32 (0.07) | -0.46 (0.16) |
| edge_1c | 48.8 | 930 | 5,513 | -148.47 | -144.92 | -20.26 | 12,480 | 151.28 | -0.16 (0.08) | -0.31 (0.14) | -0.06 (0.29) |
| day_week | 48.8 | 1209 | 7,332 | -172.77 | -169.44 | -21.76 | 15,729 | 179.27 | -0.31 (0.07) | -0.48 (0.12) | -0.20 (0.28) |
| safe_fast | 47.8 | 365 | 2,072 | -12.03 | -9.18 | -27.98 | 4,665 | 21.36 | -0.13 (0.10) | -0.05 (0.13) | +0.13 (0.29) |
| safe_now | 47.8 | 275 | 1,594 | -22.98 | -21.05 | +4.26 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
