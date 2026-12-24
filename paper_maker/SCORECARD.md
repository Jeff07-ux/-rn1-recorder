# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122400 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 35.8 | 1191 | 7,403 | -185.33 | -181.88 | -16.12 | 15,889 | 186.42 | -0.19 (0.06) | -0.33 (0.11) | -0.17 (0.16) |
| slow_5s | 35.8 | 1232 | 7,616 | -208.82 | -205.97 | +93.63 | 88,441 | 211.74 | -0.29 (0.06) | -0.36 (0.09) | -0.46 (0.19) |
| edge_1c | 35.8 | 740 | 4,300 | -112.33 | -108.85 | -26.18 | 12,480 | 115.91 | -0.16 (0.10) | -0.30 (0.15) | -0.15 (0.35) |
| day_week | 35.8 | 937 | 5,694 | -136.35 | -133.57 | -10.60 | 15,729 | 141.64 | -0.31 (0.08) | -0.48 (0.14) | -0.17 (0.34) |
| safe_fast | 34.9 | 241 | 1,244 | -18.36 | -16.17 | -28.64 | 4,665 | 20.29 | -0.10 (0.13) | +0.06 (0.17) | +0.20 (0.41) |
| safe_now | 34.9 | 268 | 1,562 | -30.42 | -28.32 | +6.21 | 3,881 | 44.70 | -0.05 (0.11) | -0.09 (0.15) | -0.48 (0.29) |
