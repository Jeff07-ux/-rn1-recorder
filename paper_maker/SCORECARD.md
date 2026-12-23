# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122303 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 14.9 | 794 | 4,893 | -157.24 | -154.21 | -7.79 | 15,889 | 160.49 | -0.23 (0.08) | -0.42 (0.16) | -0.06 (0.20) |
| slow_5s | 14.9 | 771 | 4,729 | -187.27 | -184.24 | +117.76 | 88,441 | 191.79 | -0.28 (0.07) | -0.39 (0.12) | -0.45 (0.26) |
| edge_1c | 14.9 | 472 | 2,692 | -98.17 | -96.23 | -35.60 | 12,480 | 102.97 | -0.19 (0.12) | -0.32 (0.20) | +0.28 (0.40) |
| day_week | 14.9 | 577 | 3,414 | -131.33 | -129.25 | -4.15 | 15,729 | 137.07 | -0.32 (0.11) | -0.54 (0.20) | +0.15 (0.46) |
| safe_fast | 13.9 | 239 | 1,243 | -2.77 | -0.60 | -15.70 | 4,665 | 14.04 | -0.09 (0.13) | +0.07 (0.17) | +0.23 (0.41) |
| safe_now | 13.9 | 91 | 526 | -39.22 | -38.18 | -8.61 | 3,881 | 44.70 | -0.21 (0.20) | -0.11 (0.35) | -0.38 (0.38) |
