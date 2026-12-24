# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122401 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 36.8 | 1206 | 7,446 | -187.66 | -184.51 | -18.16 | 15,889 | 187.66 | -0.20 (0.06) | -0.33 (0.11) | -0.19 (0.16) |
| slow_5s | 36.8 | 1246 | 7,664 | -212.53 | -209.57 | +92.05 | 88,441 | 212.53 | -0.29 (0.06) | -0.36 (0.08) | -0.46 (0.18) |
| edge_1c | 36.8 | 753 | 4,339 | -116.49 | -113.01 | -27.77 | 12,480 | 116.49 | -0.17 (0.10) | -0.32 (0.15) | -0.18 (0.34) |
| day_week | 36.8 | 954 | 5,744 | -139.80 | -137.49 | -13.24 | 15,729 | 141.64 | -0.32 (0.08) | -0.49 (0.14) | -0.19 (0.33) |
| safe_fast | 35.9 | 246 | 1,288 | -18.67 | -16.73 | -29.33 | 4,665 | 20.60 | -0.13 (0.13) | +0.01 (0.17) | +0.13 (0.40) |
| safe_now | 35.9 | 272 | 1,588 | -32.35 | -29.60 | +4.29 | 3,881 | 44.70 | -0.08 (0.11) | -0.13 (0.15) | -0.54 (0.30) |
