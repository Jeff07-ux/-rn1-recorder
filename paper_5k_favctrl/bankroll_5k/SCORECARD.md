# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 176 (152.1 h of data).
- **Reward:** $1,611.46 (pessimistic $720.54, optimistic $2,167.93).
- **Fill PnL** (marked to mid): $-729.12 on 3,607 fills, $57,087 traded.
- **Net:** $882.34, pessimistic $-8.58. That is about $139 per day (pessimistic $-1).
- **Hours with a positive net:** 106 of 176.

- **Open inventory now:** $4,470.41 across 173 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $540.33, pessimistic $-350.59. Inventory at liquidation $4,128.40 against $4,470.41 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +17.65% (pessimistic -0.17%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $129.91 (pessimistic $56.49, optimistic $166.92).
- **Fill PnL** (marked to mid): $7.29 on 462 fills, $7,817 traded.
- **Net:** $137.21, pessimistic $63.79. That is about $156 per day (pessimistic $73).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/00 | 21 | 10 | 5.77 | 11.54 | 17.30 | 14.94 | -0.73 | 4,478 |
| 20261226/01 | 23 | 6 | 5.28 | 1.55 | 6.83 | 4.14 | -1.56 | 4,537 |
| 20261226/02 | 22 | 21 | 5.29 | -9.26 | -3.97 | -7.01 | +0.44 | 4,611 |
| 20261226/03 | 24 | 23 | 5.84 | -11.11 | -5.27 | -8.65 | -1.02 | 4,564 |
| 20261226/04 | 22 | 4 | 1.46 | -5.28 | -3.82 | -4.68 | +0.58 | 4,499 |
| 20261226/04 | 23 | 10 | 4.41 | -7.65 | -3.23 | -5.75 | +0.92 | 4,399 |
| 20261226/05 | 21 | 10 | 5.60 | -3.65 | 1.95 | -1.33 | -0.33 | 4,282 |
| 20261226/06 | 24 | 6 | 6.04 | 8.20 | 14.24 | 10.86 | +0.74 | 4,340 |
| 20261226/07 | 17 | 24 | 4.29 | -16.81 | -12.52 | -15.13 | -2.83 | 4,539 |
| 20261226/08 | 19 | 12 | 6.19 | -34.58 | -28.39 | -31.91 | -1.81 | 4,479 |
| 20261226/09 | 19 | 14 | 3.23 | -27.02 | -23.79 | -25.74 | -0.84 | 4,342 |
| 20261226/09 | 20 | 7 | 1.53 | 11.66 | 13.18 | 12.27 | +0.68 | 4,351 |
| 20261226/10 | 21 | 3 | 6.55 | 11.36 | 17.91 | 14.98 | -6.65 | 4,268 |
| 20261226/11 | 21 | 6 | 3.37 | -5.52 | -2.15 | -4.19 | -0.24 | 4,406 |
| 20261226/12 | 19 | 8 | 3.44 | -15.75 | -12.31 | -14.23 | +0.33 | 4,427 |
| 20261226/13 | 18 | 20 | 3.44 | -9.58 | -6.14 | -8.14 | -1.84 | 4,377 |
| 20261226/14 | 25 | 24 | 5.46 | -0.58 | 4.88 | 1.82 | -0.05 | 4,379 |
| 20261226/15 | 18 | 3 | 0.84 | -19.77 | -18.93 | -19.45 | -2.89 | 4,376 |
| 20261226/15 | 23 | 12 | 5.26 | 10.03 | 15.29 | 12.21 | -0.59 | 4,387 |
| 20261226/16 | 22 | 12 | 4.52 | -13.44 | -8.92 | -11.62 | -1.62 | 4,446 |
| 20261226/17 | 22 | 11 | 6.42 | 12.60 | 19.02 | 15.41 | -0.32 | 4,395 |
| 20261226/18 | 21 | 13 | 4.42 | 2.05 | 6.46 | 3.96 | -1.61 | 4,372 |
| 20261226/19 | 21 | 29 | 5.79 | -20.63 | -14.84 | -17.49 | -0.41 | 4,396 |
| 20261226/20 | 20 | 6 | 2.97 | -2.05 | 0.92 | -1.07 | +0.68 | 4,489 |
| 20261226/23 | 21 | 3 | 2.79 | 9.92 | 12.71 | 10.97 | -2.50 | 4,486 |
| 20261227/00 | 17 | 3 | 3.91 | 7.64 | 11.55 | 9.50 | -5.50 | 4,489 |
| 20261227/01 | 16 | 4 | 2.95 | 3.46 | 6.41 | 4.81 | +1.55 | 4,524 |
| 20261227/02 | 18 | 3 | 3.36 | -2.09 | 1.27 | -0.74 | -1.02 | 4,525 |
| 20261227/03 | 18 | 9 | 4.21 | -22.03 | -17.82 | -20.02 | -2.86 | 4,642 |
| 20261227/04 | 19 | 13 | 2.30 | -12.08 | -9.78 | -11.11 | -2.18 | 4,536 |
| 20261227/04 | 17 | 0 | 1.40 | -14.53 | -13.12 | -13.94 | +nan | 4,521 |
| 20261227/05 | 18 | 13 | 4.12 | 22.42 | 26.54 | 23.84 | -0.12 | 4,446 |
| 20261227/06 | 21 | 7 | 5.72 | -9.02 | -3.30 | -5.90 | -2.52 | 4,414 |
| 20261227/07 | 22 | 5 | 5.52 | 5.35 | 10.87 | 7.74 | -0.22 | 4,421 |
| 20261227/08 | 20 | 2 | 4.33 | 14.76 | 19.09 | 16.83 | -6.74 | 4,440 |
| 20261227/09 | 21 | 23 | 5.49 | -37.20 | -31.72 | -34.56 | -4.42 | 4,506 |
| 20261227/09 | 19 | 0 | 0.22 | 0.40 | 0.62 | 0.54 | +nan | 4,507 |
| 20261227/10 | 27 | 37 | 5.91 | 31.62 | 37.53 | 34.50 | -1.45 | 4,485 |
| 20261227/11 | 24 | 37 | 6.48 | -6.40 | 0.08 | -3.62 | -1.08 | 4,521 |
| 20261227/12 | 25 | 32 | 11.41 | 41.45 | 52.86 | 46.45 | +0.83 | 4,417 |
| 20261227/13 | 26 | 30 | 6.43 | 20.66 | 27.09 | 23.11 | +0.46 | 4,559 |
| 20261227/14 | 26 | 31 | 6.75 | 7.20 | 13.96 | 10.00 | -0.24 | 4,372 |
| 20261227/15 | 25 | 19 | 7.50 | 18.24 | 25.74 | 21.69 | +0.40 | 4,392 |
| 20261227/15 | 24 | 22 | 5.86 | -41.36 | -35.50 | -39.07 | -0.05 | 4,305 |
| 20261227/16 | 27 | 34 | 9.88 | 11.35 | 21.23 | 15.95 | -0.28 | 4,294 |
| 20261227/17 | 26 | 31 | 8.94 | 18.93 | 27.88 | 22.30 | -0.35 | 4,272 |
| 20261227/18 | 28 | 34 | 8.74 | -49.38 | -40.64 | -45.88 | -0.30 | 4,332 |
| 20261227/19 | 21 | 70 | 5.68 | -12.05 | -6.36 | -9.58 | -1.62 | 4,470 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 84.29 | -215.36 | -131.07 |
| Will Variational launch a token by December 31, 2026? | 11.61 | -128.16 | -116.56 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.47 | -100.23 | -84.76 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.77 | -69.58 | -67.81 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.26 | -78.28 | -56.02 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.16 | -72.04 | -55.88 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will the highest temperature in London be 9°C on December 21? | 7.77 | 59.35 | 67.13 |
| Will "Avengers: Doomsday" gross at least $130M on its 2nd weekend? | 32.36 | 35.40 | 67.75 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.74 | 59.16 | 78.90 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.41 | 107.39 | 111.80 |
| Will Doumbe win by KO/TKO/DQ? | 16.17 | 151.61 | 167.78 |