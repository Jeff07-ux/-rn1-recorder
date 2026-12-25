# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 192 (165.3 h of data).
- **Reward:** $2,520.76 (pessimistic $1,190.10, optimistic $3,260.73).
- **Fill PnL** (marked to mid): $-1,364.57 on 3,583 fills, $67,060 traded.
- **Net:** $1,156.19, pessimistic $-174.47. That is about $168 per day (pessimistic $-25).
- **Hours with a positive net:** 113 of 192.

- **Open inventory now:** $5,505.09 across 128 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $841.19, pessimistic $-489.47. Inventory at liquidation $5,190.09 against $5,505.09 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +23.12% (pessimistic -3.49%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $73.59 (pessimistic $30.65, optimistic $106.01).
- **Fill PnL** (marked to mid): $-21.46 on 114 fills, $3,252 traded.
- **Net:** $52.12, pessimistic $9.18. That is about $62 per day (pessimistic $11).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/03 | 16 | 0 | 2.27 | -41.88 | -39.62 | -40.79 | +nan | 4,543 |
| 20261223/04 | 20 | 13 | 10.05 | -22.54 | -12.49 | -18.33 | -2.31 | 4,814 |
| 20261223/05 | 19 | 24 | 9.82 | -1.86 | 7.97 | 2.48 | -1.78 | 4,703 |
| 20261223/06 | 19 | 30 | 16.53 | -57.83 | -41.30 | -48.46 | -2.26 | 4,871 |
| 20261223/07 | 16 | 12 | 9.41 | 3.20 | 12.61 | 7.15 | +0.69 | 4,810 |
| 20261223/08 | 17 | 8 | 7.72 | 60.04 | 67.76 | 63.17 | -0.48 | 4,903 |
| 20261223/09 | 14 | 0 | 1.07 | 4.94 | 6.01 | 5.37 | +nan | 4,908 |
| 20261223/09 | 18 | 7 | 6.80 | 11.75 | 18.55 | 14.68 | +0.01 | 4,867 |
| 20261223/10 | 17 | 5 | 4.57 | -46.39 | -41.82 | -44.63 | -5.31 | 5,024 |
| 20261223/11 | 14 | 5 | 4.79 | -35.87 | -31.08 | -33.97 | -1.51 | 5,051 |
| 20261223/12 | 14 | 0 | 4.44 | -6.15 | -1.72 | -4.38 | +nan | 5,045 |
| 20261223/13 | 16 | 8 | 3.75 | -35.94 | -32.20 | -34.50 | -11.45 | 4,986 |
| 20261223/14 | 15 | 0 | 4.49 | -12.38 | -7.89 | -10.14 | +nan | 4,974 |
| 20261223/14 | 15 | 5 | 3.18 | -36.89 | -33.70 | -35.38 | -0.21 | 4,826 |
| 20261223/15 | 17 | 19 | 7.41 | -36.73 | -29.32 | -33.09 | -0.56 | 4,905 |
| 20261223/16 | 14 | 15 | 6.26 | -20.33 | -14.06 | -16.38 | -4.20 | 4,728 |
| 20261223/17 | 16 | 7 | 8.01 | 159.62 | 167.63 | 164.27 | -2.71 | 4,966 |
| 20261223/18 | 16 | 6 | 9.63 | -20.73 | -11.10 | -15.64 | -0.54 | 5,131 |
| 20261223/19 | 15 | 7 | 9.78 | 21.74 | 31.52 | 27.04 | -0.99 | 5,020 |
| 20261223/19 | 14 | 0 | 0.43 | -1.09 | -0.66 | -0.86 | +nan | 5,019 |
| 20261223/20 | 14 | 6 | 7.68 | -32.13 | -24.45 | -28.20 | +1.15 | 5,246 |
| 20261223/21 | 12 | 8 | 7.02 | 10.18 | 17.20 | 13.32 | +0.19 | 5,267 |
| 20261223/22 | 16 | 10 | 6.61 | -4.89 | 1.72 | -2.14 | -4.06 | 5,230 |
| 20261223/23 | 16 | 1 | 7.02 | 47.16 | 54.18 | 49.94 | -5.00 | 5,246 |
| 20261224/00 | 13 | 6 | 4.67 | 3.54 | 8.21 | 5.65 | -1.78 | 5,262 |
| 20261224/01 | 15 | 4 | 3.00 | -26.11 | -23.11 | -24.64 | -1.15 | 5,319 |
| 20261224/01 | 15 | 4 | 3.65 | 14.84 | 18.49 | 16.30 | -2.70 | 5,258 |
| 20261224/02 | 14 | 7 | 3.94 | -24.91 | -20.96 | -23.32 | -2.81 | 5,270 |
| 20261224/03 | 13 | 2 | 3.50 | -6.90 | -3.40 | -5.61 | +0.86 | 5,370 |
| 20261224/04 | 11 | 3 | 2.34 | -5.22 | -2.88 | -4.42 | -0.79 | 5,394 |
| 20261224/05 | 12 | 8 | 3.30 | 4.51 | 7.81 | 5.84 | -1.33 | 5,455 |
| 20261224/06 | 13 | 5 | 3.07 | 13.89 | 16.96 | 15.08 | +0.65 | 5,382 |
| 20261224/10 | 14 | 0 | 0.16 | 38.58 | 38.74 | 38.64 | +nan | 5,421 |
| 20261224/11 | 13 | 3 | 4.18 | 13.84 | 18.02 | 15.32 | -0.75 | 5,436 |
| 20261224/12 | 12 | 5 | 3.70 | -2.19 | 1.51 | -0.81 | +0.58 | 5,460 |
| 20261224/13 | 13 | 2 | 2.56 | 34.04 | 36.60 | 35.07 | +0.50 | 5,311 |
| 20261224/14 | 12 | 3 | 2.22 | 9.51 | 11.73 | 10.41 | +0.33 | 5,323 |
| 20261224/15 | 12 | 3 | 2.73 | -5.85 | -3.12 | -4.79 | -0.51 | 5,251 |
| 20261224/16 | 12 | 2 | 1.66 | 10.46 | 12.12 | 11.21 | -1.50 | 5,235 |
| 20261224/16 | 13 | 5 | 2.25 | 0.20 | 2.45 | 1.07 | +0.13 | 5,297 |
| 20261224/17 | 14 | 12 | 3.60 | -54.83 | -51.23 | -53.24 | -7.85 | 5,400 |
| 20261224/18 | 11 | 10 | 2.39 | 10.59 | 12.98 | 11.51 | +0.58 | 5,297 |
| 20261224/19 | 10 | 2 | 4.42 | -0.08 | 4.33 | 1.86 | -2.50 | 5,328 |
| 20261224/20 | 10 | 1 | 2.41 | 4.35 | 6.75 | 5.30 | +1.00 | 5,332 |
| 20261224/21 | 10 | 5 | 2.55 | -3.15 | -0.59 | -2.13 | -1.79 | 5,427 |
| 20261224/21 | 10 | 1 | 0.37 | -6.06 | -5.68 | -5.90 | -3.50 | 5,434 |
| 20261224/22 | 11 | 8 | 4.79 | -4.46 | 0.33 | -1.82 | -1.92 | 5,626 |
| 20261224/23 | 11 | 13 | 6.13 | -40.06 | -33.93 | -37.41 | -1.41 | 5,505 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 69.05 | -187.99 | -118.93 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 51.51 | -161.57 | -110.06 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 54.86 | -161.98 | -107.12 |
| Will "Avengers: Doomsday" score at least 40 on the Rotten Tomatoes Tomatometer? | 32.35 | -132.98 | -100.63 |
| Will the highest temperature in Tel Aviv be 21°C on December 21? | 2.96 | -102.65 | -99.70 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 51.06 | -145.55 | -94.49 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 81.04 | -156.22 | -75.19 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 24.93 | -89.50 | -64.57 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 92.16 | 0.94 | 93.11 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 173.61 | -74.74 | 98.87 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 21.34 | 92.49 | 113.83 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 6.00 | 123.29 | 129.30 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 112.18 | 71.18 | 183.36 |
| Will Spider-Man die in Avengers: Doomsday? | 100.12 | 86.81 | 186.94 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 239.23 | -11.30 | 227.94 |