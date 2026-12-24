# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122407 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 42.8 | 1328 | 8,140 | -210.18 | -207.14 | -22.78 | 15,889 | 210.18 | -0.21 (0.06) | -0.36 (0.11) | -0.20 (0.16) |
| slow_5s | 42.8 | 1366 | 8,358 | -253.05 | -250.55 | +82.09 | 88,441 | 253.05 | -0.30 (0.05) | -0.35 (0.08) | -0.50 (0.18) |
| edge_1c | 42.8 | 835 | 4,929 | -135.90 | -132.40 | -25.56 | 12,480 | 138.05 | -0.18 (0.09) | -0.36 (0.15) | -0.09 (0.33) |
| day_week | 42.8 | 1073 | 6,508 | -166.58 | -163.46 | -19.94 | 15,729 | 166.58 | -0.33 (0.08) | -0.54 (0.13) | -0.23 (0.31) |
| safe_fast | 41.8 | 301 | 1,672 | -15.68 | -13.05 | -27.30 | 4,665 | 21.36 | -0.15 (0.11) | -0.05 (0.15) | +0.20 (0.36) |
| safe_now | 41.8 | 275 | 1,594 | -26.93 | -25.36 | +4.64 | 3,881 | 44.70 | -0.08 (0.11) | -0.11 (0.15) | -0.56 (0.30) |
