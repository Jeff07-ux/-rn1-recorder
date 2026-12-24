# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122416 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 51.8 | 1738 | 10,634 | -221.71 | -218.47 | -28.43 | 15,889 | 246.21 | -0.22 (0.05) | -0.31 (0.10) | -0.32 (0.16) |
| slow_5s | 51.8 | 1816 | 11,008 | -301.04 | -297.63 | +73.27 | 88,441 | 307.95 | -0.32 (0.06) | -0.33 (0.08) | -0.47 (0.17) |
| edge_1c | 51.8 | 1155 | 6,894 | -161.29 | -158.23 | -29.31 | 12,480 | 180.69 | -0.22 (0.09) | -0.23 (0.13) | -0.20 (0.28) |
| day_week | 51.8 | 1502 | 8,988 | -169.47 | -166.56 | -33.59 | 15,729 | 191.55 | -0.35 (0.07) | -0.40 (0.11) | -0.26 (0.28) |
| safe_fast | 50.8 | 502 | 2,814 | -11.71 | -9.02 | -27.68 | 4,665 | 21.36 | -0.05 (0.08) | +0.04 (0.12) | +0.13 (0.29) |
| safe_now | 50.8 | 275 | 1,594 | -9.08 | -7.79 | +8.58 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
