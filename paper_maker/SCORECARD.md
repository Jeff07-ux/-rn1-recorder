# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122417 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 52.8 | 1812 | 11,012 | -217.29 | -213.83 | -28.93 | 15,889 | 246.21 | -0.23 (0.05) | -0.30 (0.09) | -0.34 (0.15) |
| slow_5s | 52.8 | 1878 | 11,377 | -291.04 | -287.26 | +71.39 | 88,441 | 307.95 | -0.32 (0.05) | -0.34 (0.08) | -0.44 (0.17) |
| edge_1c | 52.8 | 1213 | 7,155 | -152.13 | -148.98 | -29.12 | 12,480 | 180.69 | -0.23 (0.09) | -0.24 (0.12) | -0.24 (0.28) |
| day_week | 52.8 | 1557 | 9,317 | -165.46 | -162.50 | -39.91 | 15,729 | 191.55 | -0.38 (0.07) | -0.42 (0.10) | -0.33 (0.27) |
| safe_fast | 51.8 | 534 | 2,932 | -7.66 | -4.85 | -24.43 | 4,665 | 21.36 | -0.04 (0.08) | +0.08 (0.11) | +0.14 (0.28) |
| safe_now | 51.8 | 275 | 1,594 | -12.58 | -11.30 | +7.45 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
