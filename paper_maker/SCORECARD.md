# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122505 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 64.7 | 2282 | 13,951 | -230.13 | -226.34 | -26.80 | 15,889 | 246.21 | -0.20 (0.04) | -0.24 (0.08) | -0.42 (0.18) |
| slow_5s | 64.7 | 2225 | 13,618 | -318.56 | -316.24 | +56.79 | 88,441 | 318.56 | -0.32 (0.05) | -0.34 (0.07) | -0.56 (0.20) |
| edge_1c | 64.7 | 1479 | 8,914 | -178.84 | -174.55 | -21.39 | 12,480 | 180.69 | -0.20 (0.07) | -0.20 (0.11) | -0.46 (0.27) |
| day_week | 64.7 | 1921 | 11,685 | -187.78 | -183.86 | -39.61 | 15,729 | 191.55 | -0.36 (0.06) | -0.38 (0.09) | -0.55 (0.28) |
| safe_fast | 63.7 | 693 | 3,734 | -2.32 | +0.54 | -21.15 | 4,665 | 21.36 | -0.03 (0.07) | +0.11 (0.10) | +0.08 (0.23) |
| safe_now | 63.7 | 322 | 1,865 | -12.31 | -9.76 | +12.92 | 3,881 | 44.70 | -0.02 (0.10) | -0.05 (0.13) | -0.49 (0.27) |
