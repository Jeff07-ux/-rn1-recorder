# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 362 (312.5 h of data).
- **Reward:** $2,871.03 (pessimistic $1,346.64, optimistic $3,716.88).
- **Fill PnL** (marked to mid): $-1,511.33 on 4,527 fills, $90,178 traded.
- **Net:** $1,359.70, pessimistic $-164.69. That is about $104 per day (pessimistic $-13).
- **Hours with a positive net:** 216 of 362.

- **Open inventory now:** $5,048.34 across 136 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1,048.06, pessimistic $-476.33. Inventory at liquidation $4,736.70 against $5,048.34 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +27.19% (pessimistic -3.29%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $11.17 (pessimistic $4.24, optimistic $16.40).
- **Fill PnL** (marked to mid): $-79.17 on 127 fills, $3,525 traded.
- **Net:** $-68.00, pessimistic $-74.93. That is about $-77 per day (pessimistic $-85).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/03 | 10 | 5 | 1.24 | -15.43 | -14.19 | -14.96 | -0.65 | 5,087 |
| 20261230/04 | 10 | 1 | 1.17 | -10.71 | -9.54 | -10.26 | -0.50 | 5,151 |
| 20261230/04 | 10 | 0 | 0.05 | 0.00 | 0.05 | 0.02 | +nan | 5,151 |
| 20261230/05 | 10 | 7 | 1.20 | 16.41 | 17.61 | 16.88 | -0.69 | 5,165 |
| 20261230/06 | 9 | 5 | 1.53 | 4.06 | 5.59 | 4.33 | +0.66 | 5,159 |
| 20261230/07 | 9 | 4 | 0.98 | 10.61 | 11.58 | 11.03 | +0.39 | 5,327 |
| 20261230/08 | 9 | 0 | 0.54 | 4.57 | 5.10 | 4.75 | +nan | 5,332 |
| 20261230/09 | 9 | 0 | 0.51 | 1.88 | 2.39 | 2.06 | +nan | 5,334 |
| 20261230/10 | 9 | 1 | 0.23 | 1.35 | 1.58 | 1.43 | -1.50 | 5,304 |
| 20261230/10 | 9 | 1 | 0.36 | -6.31 | -5.95 | -6.18 | -1.00 | 5,481 |
| 20261230/11 | 10 | 2 | 0.44 | 1.98 | 2.42 | 2.13 | +0.65 | 5,437 |
| 20261230/12 | 10 | 1 | 2.02 | 2.14 | 4.16 | 2.98 | +0.00 | 5,361 |
| 20261230/13 | 9 | 0 | 0.55 | 1.18 | 1.73 | 1.38 | +nan | 5,362 |
| 20261230/14 | 9 | 0 | 0.48 | 0.54 | 1.02 | 0.71 | +nan | 5,363 |
| 20261230/15 | 6 | 0 | 0.20 | -0.88 | -0.68 | -0.81 | +nan | 5,362 |
| 20261230/15 | 6 | 0 | 0.05 | 0.00 | 0.05 | 0.02 | +nan | 5,362 |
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
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 21.34 | 92.49 | 113.83 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 37.38 | 84.97 | 122.35 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 6.00 | 123.29 | 129.30 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 112.18 | 71.18 | 183.36 |
| Will Spider-Man die in Avengers: Doomsday? | 100.12 | 86.81 | 186.94 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 239.23 | -11.30 | 227.94 |