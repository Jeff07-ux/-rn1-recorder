# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 263 (227.1 h of data).
- **Reward:** $2,758.62 (pessimistic $1,301.80, optimistic $3,570.66).
- **Fill PnL** (marked to mid): $-1,372.59 on 4,108 fills, $79,157 traded.
- **Net:** $1,386.03, pessimistic $-70.79. That is about $146 per day (pessimistic $-7).
- **Hours with a positive net:** 156 of 263.

- **Open inventory now:** $5,754.39 across 133 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1,025.40, pessimistic $-431.42. Inventory at liquidation $5,393.76 against $5,754.39 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +27.72% (pessimistic -1.42%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $45.19 (pessimistic $18.45, optimistic $62.11).
- **Fill PnL** (marked to mid): $53.48 on 175 fills, $4,291 traded.
- **Net:** $98.67, pessimistic $71.93. That is about $114 per day (pessimistic $83).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/23 | 10 | 8 | 2.46 | 27.62 | 30.07 | 28.96 | +0.22 | 5,054 |
| 20261226/00 | 10 | 10 | 2.61 | 8.06 | 10.68 | 9.52 | -2.51 | 4,993 |
| 20261226/01 | 11 | 5 | 3.03 | 5.55 | 8.58 | 7.34 | -0.67 | 5,024 |
| 20261226/02 | 12 | 12 | 3.47 | -11.55 | -8.08 | -9.68 | +0.46 | 4,893 |
| 20261226/03 | 12 | 6 | 2.54 | 3.44 | 5.98 | 4.62 | +1.32 | 4,872 |
| 20261226/04 | 14 | 1 | 1.64 | -6.46 | -4.82 | -5.77 | -2.50 | 4,863 |
| 20261226/04 | 14 | 4 | 3.08 | -16.74 | -13.66 | -15.40 | -2.06 | 4,807 |
| 20261226/05 | 14 | 10 | 5.36 | 4.12 | 9.48 | 6.50 | +0.41 | 4,706 |
| 20261226/06 | 14 | 8 | 6.09 | 6.06 | 12.15 | 8.56 | +0.69 | 4,880 |
| 20261226/07 | 12 | 33 | 6.84 | 21.60 | 28.44 | 24.29 | -1.50 | 4,758 |
| 20261226/08 | 13 | 5 | 6.86 | -24.05 | -17.19 | -20.34 | -2.81 | 4,801 |
| 20261226/09 | 11 | 6 | 5.06 | -1.03 | 4.03 | 1.49 | -1.61 | 4,814 |
| 20261226/09 | 12 | 1 | 1.14 | 3.06 | 4.20 | 3.54 | +1.50 | 4,814 |
| 20261226/10 | 13 | 13 | 5.47 | 0.27 | 5.74 | 2.60 | -4.00 | 5,005 |
| 20261226/11 | 12 | 7 | 3.77 | -6.74 | -2.97 | -5.39 | +0.01 | 5,110 |
| 20261226/12 | 12 | 14 | 3.80 | -22.07 | -18.27 | -20.42 | -0.55 | 5,221 |
| 20261226/13 | 11 | 12 | 3.40 | 3.36 | 6.76 | 4.86 | -0.13 | 5,123 |
| 20261226/14 | 11 | 22 | 5.18 | 6.96 | 12.13 | 9.75 | +0.66 | 4,771 |
| 20261226/15 | 11 | 0 | 0.65 | 22.06 | 22.72 | 22.37 | +nan | 4,794 |
| 20261226/15 | 13 | 7 | 4.63 | 12.63 | 17.25 | 14.79 | -2.12 | 4,819 |
| 20261226/16 | 13 | 18 | 4.05 | -7.76 | -3.71 | -6.08 | -1.84 | 5,087 |
| 20261226/17 | 12 | 11 | 5.87 | 12.61 | 18.48 | 15.25 | +0.17 | 5,272 |
| 20261226/18 | 12 | 16 | 3.41 | -9.64 | -6.22 | -8.37 | -0.89 | 5,349 |
| 20261226/19 | 13 | 22 | 5.01 | 19.93 | 24.94 | 22.76 | +0.67 | 5,288 |
| 20261226/20 | 13 | 4 | 2.56 | -2.50 | 0.06 | -1.67 | +0.17 | 5,421 |
| 20261226/23 | 13 | 2 | 1.40 | 20.47 | 21.87 | 21.01 | -0.00 | 5,344 |
| 20261227/00 | 12 | 0 | 1.64 | 22.44 | 24.08 | 23.07 | +nan | 5,367 |
| 20261227/01 | 12 | 0 | 1.83 | 4.77 | 6.60 | 5.46 | +nan | 5,372 |
| 20261227/02 | 13 | 2 | 2.36 | 12.80 | 15.16 | 14.02 | +1.00 | 5,325 |
| 20261227/03 | 13 | 5 | 1.77 | -33.83 | -32.06 | -33.15 | -1.68 | 5,397 |
| 20261227/04 | 13 | 13 | 1.04 | -16.80 | -15.76 | -16.40 | -0.81 | 5,455 |
| 20261227/04 | 12 | 3 | 0.70 | 4.52 | 5.22 | 4.78 | -1.50 | 5,439 |
| 20261227/05 | 14 | 13 | 1.76 | 32.75 | 34.51 | 33.46 | -0.03 | 5,408 |
| 20261227/06 | 14 | 3 | 1.73 | -13.86 | -12.13 | -13.17 | -5.99 | 5,414 |
| 20261227/07 | 12 | 3 | 1.23 | 3.74 | 4.97 | 4.22 | -2.36 | 5,534 |
| 20261227/08 | 13 | 4 | 1.35 | 16.21 | 17.57 | 16.74 | -4.48 | 5,551 |
| 20261227/09 | 12 | 3 | 2.52 | -16.20 | -13.68 | -14.99 | -2.00 | 5,580 |
| 20261227/09 | 10 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 5,580 |
| 20261227/10 | 14 | 6 | 1.80 | 47.25 | 49.05 | 48.07 | -0.21 | 5,459 |
| 20261227/11 | 13 | 10 | 2.37 | -7.40 | -5.03 | -6.46 | +0.15 | 5,422 |
| 20261227/12 | 13 | 26 | 2.11 | -3.73 | -1.63 | -2.81 | +1.01 | 5,564 |
| 20261227/13 | 13 | 8 | 2.21 | 10.90 | 13.11 | 11.68 | -1.30 | 5,511 |
| 20261227/14 | 14 | 10 | 3.08 | 14.02 | 17.09 | 15.30 | +0.70 | 5,520 |
| 20261227/15 | 12 | 19 | 1.30 | 19.08 | 20.38 | 19.62 | -0.31 | 5,466 |
| 20261227/15 | 12 | 4 | 1.72 | -11.72 | -9.99 | -11.06 | -2.10 | 5,450 |
| 20261227/16 | 13 | 3 | 2.04 | 18.23 | 20.27 | 19.05 | +0.99 | 5,490 |
| 20261227/17 | 13 | 10 | 2.58 | 12.99 | 15.57 | 14.02 | +0.93 | 5,555 |
| 20261227/18 | 13 | 24 | 4.07 | -80.65 | -76.59 | -78.83 | -0.30 | 5,754 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 100.42 | -234.34 | -133.92 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 69.05 | -187.99 | -118.93 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 51.51 | -161.57 | -110.06 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 54.86 | -161.98 | -107.12 |
| Will "Avengers: Doomsday" score at least 40 on the Rotten Tomatoes Tomatometer? | 32.35 | -132.98 | -100.63 |
| Will the highest temperature in Tel Aviv be 21°C on December 21? | 2.96 | -102.65 | -99.70 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 24.93 | -89.50 | -64.57 |
| Will "Zero A.D." gross at least $4M on its 2nd weekend? | 17.48 | -75.61 | -58.13 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 173.61 | -74.74 | 98.87 |
| Will 4 Jensen Huang affairs be reported by December 31? | 34.40 | 74.15 | 108.55 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 21.34 | 92.49 | 113.83 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 6.00 | 123.29 | 129.30 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 112.18 | 71.18 | 183.36 |
| Will Spider-Man die in Avengers: Doomsday? | 100.12 | 86.81 | 186.94 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 239.23 | -11.30 | 227.94 |