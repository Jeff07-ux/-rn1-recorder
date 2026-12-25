# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122502 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 61.7 | 2216 | 13,582 | -224.20 | -221.62 | -24.51 | 15,889 | 246.21 | -0.20 (0.04) | -0.24 (0.08) | -0.39 (0.18) |
| slow_5s | 61.7 | 2198 | 13,443 | -312.73 | -310.56 | +60.20 | 88,441 | 312.73 | -0.32 (0.05) | -0.34 (0.07) | -0.55 (0.20) |
| edge_1c | 61.7 | 1435 | 8,654 | -166.67 | -164.65 | -22.27 | 12,480 | 180.69 | -0.22 (0.08) | -0.21 (0.11) | -0.43 (0.28) |
| day_week | 61.7 | 1858 | 11,312 | -176.63 | -174.21 | -36.52 | 15,729 | 191.55 | -0.36 (0.06) | -0.38 (0.09) | -0.52 (0.29) |
| safe_fast | 60.7 | 673 | 3,615 | -2.11 | +0.22 | -22.91 | 4,665 | 21.36 | -0.03 (0.07) | +0.11 (0.10) | +0.08 (0.24) |
| safe_now | 60.7 | 303 | 1,743 | -12.10 | -10.42 | +12.19 | 3,881 | 44.70 | -0.04 (0.10) | -0.05 (0.14) | -0.49 (0.28) |
