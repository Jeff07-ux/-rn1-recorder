# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122514 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 73.7 | 2659 | 15,997 | -223.38 | -219.51 | -41.04 | 15,889 | 246.21 | -0.21 (0.04) | -0.21 (0.07) | -0.33 (0.17) |
| slow_5s | 73.7 | 2320 | 14,080 | -335.24 | -332.82 | +65.35 | 88,441 | 336.68 | -0.31 (0.05) | -0.34 (0.07) | -0.54 (0.19) |
| edge_1c | 73.7 | 1731 | 10,245 | -199.68 | -195.70 | -25.26 | 12,480 | 220.13 | -0.19 (0.07) | -0.16 (0.10) | -0.38 (0.25) |
| day_week | 73.7 | 2338 | 13,859 | -213.62 | -210.67 | -60.73 | 15,729 | 224.56 | -0.34 (0.05) | -0.35 (0.08) | -0.46 (0.25) |
| safe_fast | 72.7 | 874 | 4,633 | +0.88 | +5.82 | -26.69 | 4,665 | 21.36 | -0.10 (0.07) | +0.06 (0.09) | +0.06 (0.21) |
| safe_now | 72.7 | 539 | 2,978 | -13.42 | -9.75 | +7.55 | 3,881 | 44.70 | +0.00 (0.09) | +0.01 (0.11) | -0.20 (0.24) |
