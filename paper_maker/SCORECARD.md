# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122307 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 18.9 | 860 | 5,363 | -163.73 | -159.67 | -8.94 | 15,889 | 163.73 | -0.21 (0.08) | -0.39 (0.15) | -0.05 (0.19) |
| slow_5s | 18.9 | 855 | 5,261 | -201.16 | -196.17 | +113.21 | 88,441 | 201.16 | -0.26 (0.06) | -0.36 (0.11) | -0.39 (0.24) |
| edge_1c | 18.9 | 507 | 3,001 | -108.46 | -103.16 | -36.19 | 12,480 | 108.46 | -0.14 (0.11) | -0.26 (0.19) | +0.32 (0.37) |
| day_week | 18.9 | 632 | 3,893 | -141.64 | -136.68 | -3.77 | 15,729 | 141.64 | -0.29 (0.11) | -0.48 (0.19) | +0.20 (0.42) |
| safe_fast | 17.9 | 239 | 1,243 | -5.80 | -3.70 | -17.06 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 17.9 | 119 | 686 | -38.60 | -36.22 | -5.98 | 3,881 | 44.70 | -0.08 (0.17) | -0.04 (0.30) | -0.20 (0.32) |
