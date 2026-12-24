# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122403 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 38.8 | 1217 | 7,487 | -191.85 | -188.85 | -19.47 | 15,889 | 191.85 | -0.20 (0.06) | -0.34 (0.11) | -0.19 (0.16) |
| slow_5s | 38.8 | 1260 | 7,732 | -221.63 | -219.13 | +87.53 | 88,441 | 221.63 | -0.29 (0.06) | -0.36 (0.08) | -0.46 (0.18) |
| edge_1c | 38.8 | 768 | 4,393 | -121.12 | -117.95 | -28.78 | 12,480 | 121.12 | -0.16 (0.09) | -0.31 (0.15) | -0.18 (0.34) |
| day_week | 38.8 | 963 | 5,780 | -147.94 | -145.44 | -16.02 | 15,729 | 147.94 | -0.31 (0.08) | -0.49 (0.14) | -0.21 (0.33) |
| safe_fast | 37.8 | 254 | 1,324 | -19.17 | -17.38 | -29.40 | 4,665 | 21.21 | -0.12 (0.13) | +0.02 (0.17) | +0.14 (0.40) |
| safe_now | 37.8 | 275 | 1,594 | -33.34 | -31.22 | +4.31 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
