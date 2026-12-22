# Maker at the best bid and ask, 6 paper accounts of $500

No real orders. Hours 2026122213 to 2026122218 UTC. Rules fixed on 2026-12-22 (paper_maker.py). Judge first by the gain 10 minutes after a fill: it must be more than twice its error (in brackets). Without direction = profit at mid price minus what the coins' own moves gave: that is the skill of the bot. Rebates are left out: an account of this size gets none.

| Account | Hours | Fills | Bought $ | Profit if sold now $ | Profit at mid price $ | Without direction $ | Largest exposure $ | Worst drop $ | 10 s c | 60 s c | 10 min c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | 6.0 | 129 | 842 | -24.39 | -22.35 | -11.30 | 1,936 | 24.39 | -0.39 (0.18) | -0.39 (0.19) | +0.05 (0.34) |
| slow_5s | 6.0 | 156 | 926 | -12.41 | -10.54 | -10.76 | 1,506 | 12.41 | -0.52 (0.16) | -0.35 (0.15) | -0.53 (0.59) |
| edge_1c | 6.0 | 64 | 389 | -12.22 | -10.96 | -5.79 | 3,146 | 13.92 | -0.63 (0.29) | +0.02 (0.30) | -0.76 (0.68) |
| day_week | 6.0 | 90 | 571 | -26.02 | -24.81 | -12.19 | 2,256 | 26.02 | -0.63 (0.23) | -0.59 (0.25) | -0.06 (0.50) |
| safe_fast | 5.0 | 33 | 195 | -4.51 | -3.65 | -3.48 | 685 | 4.51 | -0.48 (0.31) | +0.16 (0.44) | -0.34 (0.89) |
| safe_now | 5.0 | 37 | 227 | -7.12 | -6.27 | -2.90 | 583 | 7.12 | -0.47 (0.29) | +0.12 (0.39) | -0.32 (0.57) |
