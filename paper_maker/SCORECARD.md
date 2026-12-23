# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122318 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 29.9 | 1080 | 6,851 | -177.80 | -174.38 | -8.00 | 15,889 | 183.87 | -0.18 (0.06) | -0.33 (0.12) | -0.15 (0.17) |
| slow_5s | 29.9 | 1128 | 7,001 | -202.79 | -199.76 | +99.06 | 88,441 | 211.74 | -0.28 (0.06) | -0.35 (0.09) | -0.46 (0.20) |
| edge_1c | 29.9 | 672 | 4,036 | -112.44 | -108.65 | -22.50 | 12,480 | 115.91 | -0.13 (0.09) | -0.27 (0.15) | +0.03 (0.32) |
| day_week | 29.9 | 852 | 5,277 | -134.09 | -131.49 | -5.04 | 15,729 | 141.64 | -0.30 (0.08) | -0.46 (0.15) | -0.13 (0.35) |
| safe_fast | 28.9 | 239 | 1,243 | -14.93 | -13.23 | -27.12 | 4,665 | 17.17 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 28.9 | 231 | 1,419 | -32.74 | -29.59 | +3.85 | 3,881 | 44.70 | -0.05 (0.11) | -0.07 (0.16) | -0.44 (0.32) |
