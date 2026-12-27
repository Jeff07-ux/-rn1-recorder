# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 159 (137.0 h of data).
- **Reward:** $1,500.21 (pessimistic $668.70, optimistic $2,033.42).
- **Fill PnL** (marked to mid): $-463.13 on 3,287 fills, $49,911 traded.
- **Net:** $1,037.08, pessimistic $205.57. That is about $182 per day (pessimistic $36).
- **Hours with a positive net:** 104 of 159.

- **Open inventory now:** $4,224.88 across 166 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $698.92, pessimistic $-132.59. Inventory at liquidation $3,886.72 against $4,224.88 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +20.74% (pessimistic +4.11%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $89.06 (pessimistic $36.38, optimistic $121.06).
- **Fill PnL** (marked to mid): $-48.58 on 250 fills, $4,070 traded.
- **Net:** $40.48, pessimistic $-12.20. That is about $47 per day (pessimistic $-14).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/07 | 29 | 9 | 7.57 | 3.52 | 11.09 | 6.63 | -0.89 | 4,236 |
| 20261225/08 | 24 | 8 | 5.15 | -15.91 | -10.75 | -14.05 | +0.92 | 4,173 |
| 20261225/08 | 24 | 5 | 1.97 | 2.92 | 4.88 | 3.72 | +1.00 | 4,197 |
| 20261225/09 | 25 | 14 | 5.82 | -13.14 | -7.32 | -10.80 | -1.02 | 4,301 |
| 20261225/10 | 28 | 6 | 6.76 | 4.40 | 11.16 | 7.23 | -1.52 | 4,246 |
| 20261225/11 | 28 | 5 | 6.57 | 3.01 | 9.57 | 5.68 | -3.36 | 4,321 |
| 20261225/12 | 25 | 7 | 5.12 | 17.57 | 22.69 | 19.86 | -3.54 | 4,228 |
| 20261225/13 | 26 | 0 | 4.07 | -4.51 | -0.44 | -2.85 | +nan | 4,224 |
| 20261225/17 | 17 | 0 | 2.27 | -1.28 | 0.99 | -0.41 | +nan | 4,223 |
| 20261225/18 | 23 | 0 | 4.30 | -3.79 | 0.51 | -1.93 | +nan | 4,219 |
| 20261225/19 | 22 | 6 | 5.99 | 1.86 | 7.85 | 4.44 | -0.32 | 4,246 |
| 20261225/20 | 26 | 4 | 3.01 | -0.62 | 2.39 | 0.56 | -0.13 | 4,210 |
| 20261225/21 | 22 | 8 | 3.01 | -16.95 | -13.94 | -15.77 | -4.77 | 4,204 |
| 20261225/22 | 24 | 11 | 3.99 | -0.30 | 3.69 | 1.41 | -2.06 | 4,275 |
| 20261225/22 | 20 | 0 | 0.53 | -0.21 | 0.32 | 0.01 | +nan | 4,275 |
| 20261225/23 | 25 | 15 | 4.27 | 16.67 | 20.94 | 18.41 | -0.29 | 4,241 |
| 20261226/00 | 24 | 16 | 4.74 | -12.54 | -7.80 | -9.91 | -2.32 | 4,380 |
| 20261226/01 | 28 | 7 | 5.29 | 2.44 | 7.73 | 4.82 | -0.68 | 4,418 |
| 20261226/02 | 24 | 16 | 3.88 | -2.42 | 1.46 | -0.78 | +0.48 | 4,460 |
| 20261226/03 | 28 | 25 | 3.94 | 10.83 | 14.77 | 12.30 | +0.71 | 4,578 |
| 20261226/04 | 27 | 4 | 1.01 | 5.82 | 6.83 | 6.22 | +0.06 | 4,369 |
| 20261226/04 | 28 | 11 | 2.82 | -10.52 | -7.70 | -9.33 | -0.26 | 4,237 |
| 20261226/05 | 27 | 16 | 6.61 | -6.69 | -0.08 | -3.99 | -0.81 | 4,249 |
| 20261226/06 | 28 | 14 | 5.39 | 23.74 | 29.13 | 25.97 | +0.13 | 4,256 |
| 20261226/07 | 22 | 28 | 5.84 | -1.28 | 4.57 | 1.14 | -0.24 | 4,308 |
| 20261226/08 | 24 | 17 | 5.86 | -33.00 | -27.14 | -30.43 | -1.81 | 4,319 |
| 20261226/09 | 24 | 8 | 3.50 | -3.61 | -0.11 | -2.23 | +0.07 | 4,228 |
| 20261226/09 | 23 | 7 | 1.22 | 6.88 | 8.10 | 7.34 | +0.68 | 4,233 |
| 20261226/10 | 22 | 1 | 4.68 | 8.89 | 13.57 | 11.75 | -9.50 | 4,204 |
| 20261226/11 | 23 | 6 | 3.51 | -0.52 | 2.99 | 0.82 | -0.97 | 4,319 |
| 20261226/12 | 22 | 2 | 4.48 | -7.20 | -2.73 | -5.11 | +2.00 | 4,396 |
| 20261226/13 | 20 | 14 | 3.68 | -3.62 | 0.07 | -2.10 | +0.04 | 4,382 |
| 20261226/14 | 27 | 17 | 5.14 | 2.54 | 7.68 | 4.67 | +0.99 | 4,235 |
| 20261226/15 | 20 | 1 | 0.77 | 5.00 | 5.78 | 5.29 | +2.50 | 4,223 |
| 20261226/15 | 26 | 10 | 5.52 | 10.43 | 15.95 | 12.72 | -1.65 | 4,264 |
| 20261226/16 | 25 | 18 | 3.38 | 3.10 | 6.49 | 4.40 | -1.67 | 4,393 |
| 20261226/17 | 24 | 15 | 4.98 | 6.06 | 11.04 | 8.21 | -0.49 | 4,515 |
| 20261226/18 | 20 | 23 | 4.53 | -11.53 | -7.00 | -9.52 | -1.00 | 4,568 |
| 20261226/19 | 21 | 24 | 4.39 | -6.38 | -1.99 | -4.50 | -0.80 | 4,405 |
| 20261226/20 | 20 | 3 | 1.79 | -10.87 | -9.08 | -10.13 | +0.10 | 4,493 |
| 20261226/23 | 23 | 4 | 3.23 | 3.31 | 6.54 | 4.64 | +1.07 | 4,492 |
| 20261227/00 | 20 | 4 | 3.70 | 16.34 | 20.04 | 17.29 | -0.95 | 4,468 |
| 20261227/01 | 18 | 1 | 3.57 | 3.79 | 7.36 | 4.54 | +0.50 | 4,470 |
| 20261227/02 | 20 | 3 | 2.71 | 3.84 | 6.55 | 4.96 | -1.02 | 4,441 |
| 20261227/03 | 18 | 8 | 3.01 | -39.38 | -36.36 | -38.21 | -3.54 | 4,448 |
| 20261227/04 | 21 | 13 | 2.53 | -31.89 | -29.36 | -30.87 | -2.53 | 4,339 |
| 20261227/04 | 17 | 1 | 1.47 | 6.71 | 8.18 | 7.29 | +0.50 | 4,342 |
| 20261227/05 | 19 | 22 | 5.55 | 23.80 | 29.34 | 25.87 | +0.45 | 4,225 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.16 | -130.71 | -116.55 |
| Will Variational launch a token by December 31, 2026? | 12.86 | -94.33 | -81.47 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 77.50 | -133.60 | -56.10 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.66 | 47.56 | 69.23 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |
| Will Paul vs. Doumbe go the distance? | 11.09 | 119.42 | 130.51 |
| Will Doumbe win by KO/TKO/DQ? | 17.25 | 183.84 | 201.09 |