# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122402 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 37.8 | 1213 | 7,476 | -188.81 | -186.16 | -19.28 | 15,889 | 188.81 | -0.20 (0.06) | -0.34 (0.11) | -0.19 (0.16) |
| slow_5s | 37.8 | 1252 | 7,697 | -216.17 | -213.76 | +88.85 | 88,441 | 216.17 | -0.29 (0.06) | -0.36 (0.08) | -0.47 (0.18) |
| edge_1c | 37.8 | 760 | 4,358 | -118.12 | -115.43 | -28.99 | 12,480 | 118.12 | -0.17 (0.10) | -0.32 (0.15) | -0.19 (0.34) |
| day_week | 37.8 | 959 | 5,763 | -142.06 | -139.95 | -14.58 | 15,729 | 142.06 | -0.32 (0.08) | -0.49 (0.14) | -0.20 (0.33) |
| safe_fast | 36.9 | 248 | 1,292 | -19.28 | -17.86 | -30.01 | 4,665 | 21.21 | -0.13 (0.13) | +0.02 (0.17) | +0.11 (0.40) |
| safe_now | 36.9 | 275 | 1,594 | -32.29 | -30.42 | +3.77 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
