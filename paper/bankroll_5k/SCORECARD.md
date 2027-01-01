# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 378 (326.1 h of data).
- **Reward:** $2,874.98 (pessimistic $1,348.05, optimistic $3,722.02).
- **Fill PnL** (marked to mid): $-1,603.39 on 4,606 fills, $91,354 traded.
- **Net:** $1,271.59, pessimistic $-255.34. That is about $94 per day (pessimistic $-19).
- **Hours with a positive net:** 222 of 378.

- **Open inventory now:** $5,190.73 across 136 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $957.78, pessimistic $-569.15. Inventory at liquidation $4,876.92 against $5,190.73 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +25.43% (pessimistic -5.11%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $8.29 (pessimistic $3.18, optimistic $12.00).
- **Fill PnL** (marked to mid): $-139.83 on 125 fills, $2,391 traded.
- **Net:** $-131.54, pessimistic $-136.66. That is about $-156 per day (pessimistic $-162).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/16 | 6 | 1 | 0.18 | 1.30 | 1.49 | 1.36 | +1.00 | 5,396 |
| 20261230/17 | 6 | 1 | 0.19 | -1.45 | -1.26 | -1.40 | +0.50 | 5,435 |
| 20261230/18 | 6 | 0 | 0.14 | -3.43 | -3.29 | -3.38 | +nan | 5,432 |
| 20261230/19 | 6 | 0 | 0.23 | -0.47 | -0.24 | -0.40 | +nan | 5,431 |
| 20261230/20 | 6 | 0 | 0.17 | 1.49 | 1.66 | 1.54 | +nan | 5,433 |
| 20261230/21 | 6 | 0 | 0.06 | 1.27 | 1.33 | 1.29 | +nan | 5,434 |
| 20261231/00 | 8 | 1 | 0.43 | 14.53 | 14.97 | 14.70 | +0.50 | 5,444 |
| 20261231/01 | 7 | 1 | 0.29 | -10.24 | -9.95 | -10.14 | +0.50 | 5,355 |
| 20261231/02 | 7 | 2 | 0.24 | -5.75 | -5.52 | -5.67 | +1.00 | 5,366 |
| 20261231/03 | 7 | 2 | 0.58 | -26.88 | -26.30 | -26.64 | -0.99 | 5,403 |
| 20261231/04 | 7 | 4 | 0.39 | 5.89 | 6.28 | 6.02 | +0.50 | 5,340 |
| 20261231/05 | 7 | 2 | 0.29 | 9.91 | 10.20 | 10.01 | +0.98 | 5,421 |
| 20261231/05 | 7 | 0 | 0.12 | -24.02 | -23.90 | -23.98 | +nan | 5,397 |
| 20261231/06 | 7 | 5 | 0.37 | 9.44 | 9.81 | 9.58 | +0.92 | 5,511 |
| 20261231/07 | 7 | 11 | 0.33 | -52.27 | -51.94 | -52.16 | +0.47 | 5,326 |
| 20261231/08 | 7 | 6 | 0.26 | -5.50 | -5.23 | -5.40 | -0.50 | 5,459 |
| 20261231/09 | 7 | 4 | 0.27 | 16.24 | 16.51 | 16.32 | +0.70 | 5,365 |
| 20261231/10 | 8 | 12 | 0.89 | 12.54 | 13.43 | 12.86 | +0.55 | 5,094 |
| 20261231/11 | 8 | 9 | 1.15 | 0.33 | 1.49 | 0.78 | -0.13 | 5,230 |
| 20261231/12 | 7 | 16 | 0.58 | 17.79 | 18.37 | 18.02 | -0.60 | 5,266 |
| 20261231/13 | 7 | 5 | 0.59 | 1.17 | 1.76 | 1.36 | +0.56 | 5,245 |
| 20261231/14 | 7 | 1 | 0.33 | 4.49 | 4.82 | 4.61 | +0.50 | 5,277 |
| 20261231/15 | 7 | 2 | 0.30 | 5.72 | 6.02 | 5.82 | +1.38 | 5,227 |
| 20261231/16 | 7 | 0 | 0.12 | -0.49 | -0.38 | -0.46 | +nan | 5,226 |
| 20261231/16 | 7 | 1 | 0.19 | 8.84 | 9.02 | 8.90 | -1.50 | 5,143 |
| 20261231/17 | 7 | 2 | 0.29 | -8.16 | -7.87 | -8.05 | +1.00 | 5,169 |
| 20261231/18 | 7 | 10 | 0.41 | 21.80 | 22.21 | 21.94 | -0.65 | 5,161 |
| 20261231/19 | 8 | 11 | 0.57 | 34.69 | 35.26 | 34.90 | +0.47 | 5,199 |
| 20261231/20 | 10 | 5 | 1.24 | 33.55 | 34.79 | 34.08 | +0.10 | 5,417 |
| 20261231/21 | 8 | 2 | 0.62 | -20.78 | -20.16 | -20.54 | +0.50 | 5,364 |
| 20261231/21 | 8 | 0 | 0.07 | -0.16 | -0.09 | -0.13 | +nan | 5,364 |
| 20261231/22 | 9 | 15 | 0.95 | -117.53 | -116.59 | -117.11 | -1.60 | 5,048 |
| 20261231/23 | 7 | 40 | 0.20 | 13.21 | 13.41 | 13.27 | +2.65 | 5,095 |
| 20270101/00 | 7 | 15 | 0.25 | 1.49 | 1.74 | 1.56 | +0.33 | 5,127 |
| 20270101/01 | 8 | 4 | 0.80 | -2.21 | -1.41 | -2.01 | +0.95 | 5,160 |
| 20270101/02 | 7 | 16 | 0.24 | -84.61 | -84.37 | -84.53 | -1.51 | 5,076 |
| 20270101/03 | 7 | 0 | 0.03 | 0.54 | 0.56 | 0.55 | +nan | 5,077 |
| 20270101/09 | 6 | 0 | 0.01 | -8.74 | -8.73 | -8.74 | +nan | 5,068 |
| 20270101/10 | 6 | 0 | 0.17 | -7.30 | -7.12 | -7.24 | +nan | 5,061 |
| 20270101/11 | 6 | 0 | 0.12 | -0.89 | -0.77 | -0.85 | +nan | 5,060 |
| 20270101/12 | 7 | 0 | 0.14 | -4.77 | -4.63 | -4.72 | +nan | 5,055 |
| 20270101/13 | 7 | 0 | 0.28 | -0.20 | 0.07 | -0.12 | +nan | 5,055 |
| 20270101/14 | 6 | 0 | 0.10 | -1.71 | -1.61 | -1.68 | +nan | 5,053 |
| 20270101/15 | 6 | 0 | 0.03 | 2.21 | 2.24 | 2.22 | +nan | 5,056 |
| 20270101/15 | 7 | 1 | 0.08 | 4.20 | 4.28 | 4.23 | +0.45 | 5,146 |
| 20270101/16 | 7 | 2 | 0.86 | -1.47 | -0.62 | -1.06 | -2.42 | 5,182 |
| 20270101/17 | 7 | 0 | 0.35 | -0.81 | -0.46 | -0.66 | +nan | 5,182 |
| 20270101/18 | 7 | 1 | 0.30 | -0.98 | -0.68 | -0.87 | +0.70 | 5,191 |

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
| Will 4 Jensen Huang affairs be reported by December 31? | 47.07 | -105.54 | -58.47 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 173.61 | -74.74 | 98.87 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 21.34 | 92.49 | 113.83 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 37.38 | 84.97 | 122.35 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 6.00 | 123.29 | 129.30 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 112.18 | 71.18 | 183.36 |
| Will Spider-Man die in Avengers: Doomsday? | 100.12 | 86.81 | 186.94 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 239.23 | -11.30 | 227.94 |