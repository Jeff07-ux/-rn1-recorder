# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122522 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 81.6 | 2767 | 16,642 | -226.60 | -224.52 | -42.35 | 15,889 | 246.21 | -0.20 (0.04) | -0.23 (0.07) | -0.33 (0.16) |
| slow_5s | 81.6 | 2352 | 14,236 | -345.76 | -343.97 | +63.38 | 88,441 | 345.76 | -0.31 (0.05) | -0.35 (0.07) | -0.55 (0.19) |
| edge_1c | 81.6 | 1899 | 11,127 | -188.48 | -186.18 | -11.30 | 12,480 | 220.13 | -0.15 (0.06) | -0.15 (0.09) | -0.20 (0.24) |
| day_week | 81.6 | 2602 | 15,144 | -213.14 | -211.04 | -63.64 | 15,729 | 224.56 | -0.32 (0.05) | -0.36 (0.08) | -0.39 (0.23) |
| safe_fast | 80.7 | 941 | 4,940 | +16.74 | +19.55 | -18.77 | 4,665 | 21.36 | -0.05 (0.07) | +0.09 (0.08) | +0.10 (0.21) |
| safe_now | 80.7 | 624 | 3,250 | -3.28 | -1.12 | +16.13 | 3,881 | 44.70 | +0.02 (0.08) | +0.02 (0.10) | -0.12 (0.22) |
