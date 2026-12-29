# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 207 (177.6 h of data).
- **Reward:** $1,790.63 (pessimistic $788.01, optimistic $2,381.78).
- **Fill PnL** (marked to mid): $-521.80 on 4,006 fills, $64,892 traded.
- **Net:** $1,268.83, pessimistic $266.21. That is about $171 per day (pessimistic $36).
- **Hours with a positive net:** 138 of 207.

- **Open inventory now:** $4,594.13 across 181 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $934.60, pessimistic $-68.02. Inventory at liquidation $4,259.90 against $4,594.13 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +25.38% (pessimistic +5.32%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $111.50 (pessimistic $44.11, optimistic $159.99).
- **Fill PnL** (marked to mid): $-21.48 on 213 fills, $4,708 traded.
- **Net:** $90.02, pessimistic $22.63. That is about $106 per day (pessimistic $27).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/03 | 16 | 11 | 4.56 | -26.92 | -22.35 | -24.79 | -2.65 | 4,442 |
| 20261227/04 | 18 | 16 | 2.40 | -9.16 | -6.76 | -8.17 | -1.86 | 4,317 |
| 20261227/04 | 16 | 0 | 1.74 | 6.45 | 8.19 | 7.14 | +nan | 4,324 |
| 20261227/05 | 18 | 12 | 6.00 | 13.92 | 19.92 | 16.25 | +0.71 | 4,291 |
| 20261227/06 | 21 | 13 | 4.73 | 7.89 | 12.62 | 9.83 | +0.18 | 4,296 |
| 20261227/07 | 21 | 4 | 4.19 | -3.24 | 0.96 | -1.48 | -0.41 | 4,313 |
| 20261227/08 | 20 | 4 | 7.44 | 12.57 | 20.01 | 17.46 | -4.38 | 4,326 |
| 20261227/09 | 19 | 27 | 3.87 | -23.42 | -19.55 | -21.94 | -3.43 | 4,407 |
| 20261227/09 | 17 | 0 | 0.24 | 0.00 | 0.24 | 0.15 | +nan | 4,407 |
| 20261227/10 | 25 | 31 | 5.68 | 9.39 | 15.07 | 12.49 | -1.95 | 4,399 |
| 20261227/11 | 23 | 41 | 6.61 | -0.06 | 6.55 | 2.79 | -1.14 | 4,417 |
| 20261227/12 | 24 | 32 | 9.72 | 28.61 | 38.33 | 32.35 | +0.76 | 4,294 |
| 20261227/13 | 23 | 30 | 7.13 | 14.42 | 21.55 | 17.16 | +0.29 | 4,351 |
| 20261227/14 | 25 | 38 | 11.49 | 3.45 | 14.95 | 7.94 | -0.07 | 4,330 |
| 20261227/15 | 23 | 23 | 7.76 | 12.48 | 20.24 | 16.02 | -0.00 | 4,311 |
| 20261227/15 | 23 | 27 | 10.69 | -35.52 | -24.83 | -30.58 | +0.62 | 4,396 |
| 20261227/16 | 26 | 26 | 10.10 | 1.68 | 11.79 | 5.76 | -0.08 | 4,285 |
| 20261227/17 | 25 | 23 | 8.47 | 3.60 | 12.07 | 6.81 | -0.48 | 4,270 |
| 20261227/18 | 26 | 52 | 12.90 | -25.20 | -12.30 | -19.86 | -0.21 | 4,271 |
| 20261227/19 | 19 | 76 | 31.84 | -27.17 | 4.66 | -20.12 | -2.00 | 4,428 |
| 20261227/20 | 21 | 39 | 5.62 | 8.41 | 14.03 | 10.45 | -1.48 | 4,385 |
| 20261227/20 | 19 | 2 | 0.95 | -4.43 | -3.48 | -3.99 | +0.26 | 4,376 |
| 20261227/21 | 19 | 22 | 6.44 | -5.12 | 1.31 | -2.60 | -1.15 | 4,308 |
| 20261227/22 | 22 | 37 | 6.97 | -4.53 | 2.44 | -1.66 | -0.71 | 4,452 |
| 20261227/23 | 19 | 14 | 5.78 | -10.06 | -4.28 | -7.74 | -1.17 | 4,376 |
| 20261228/00 | 19 | 15 | 4.72 | -1.06 | 3.66 | 0.53 | -0.03 | 4,447 |
| 20261228/01 | 23 | 17 | 6.02 | 5.36 | 11.37 | 7.64 | +0.90 | 4,431 |
| 20261228/02 | 20 | 5 | 1.16 | 6.37 | 7.52 | 6.78 | -0.45 | 4,438 |
| 20261228/08 | 15 | 30 | 7.45 | -24.86 | -17.41 | -22.14 | -1.61 | 4,430 |
| 20261228/09 | 19 | 19 | 8.66 | -8.46 | 0.20 | -4.61 | -0.70 | 4,533 |
| 20261228/10 | 18 | 14 | 3.94 | 11.89 | 15.83 | 13.39 | +0.54 | 4,473 |
| 20261228/11 | 22 | 20 | 16.53 | -7.67 | 8.86 | -1.52 | -0.85 | 4,434 |
| 20261228/12 | 24 | 11 | 9.59 | 22.54 | 32.12 | 26.37 | +0.14 | 4,459 |
| 20261228/13 | 23 | 7 | 2.07 | -21.63 | -19.56 | -20.86 | -2.19 | 4,445 |
| 20261228/13 | 22 | 4 | 0.98 | -2.18 | -1.20 | -1.74 | -0.33 | 4,470 |
| 20261228/14 | 24 | 4 | 2.38 | -1.80 | 0.57 | -0.88 | -0.40 | 4,495 |
| 20261228/15 | 23 | 6 | 2.06 | 2.30 | 4.36 | 3.19 | -1.13 | 4,582 |
| 20261228/16 | 21 | 5 | 1.83 | -2.02 | -0.19 | -1.24 | -0.15 | 4,663 |
| 20261228/17 | 24 | 5 | 5.02 | -7.59 | -2.57 | -5.62 | -1.45 | 4,569 |
| 20261228/18 | 24 | 4 | 3.32 | 0.47 | 3.79 | 1.59 | -0.33 | 4,616 |
| 20261228/19 | 20 | 0 | 0.48 | -0.99 | -0.51 | -0.80 | +nan | 4,615 |
| 20261228/19 | 20 | 6 | 4.19 | -4.45 | -0.26 | -2.81 | -1.49 | 4,674 |
| 20261228/20 | 21 | 4 | 4.57 | 6.47 | 11.04 | 8.39 | +0.33 | 4,605 |
| 20261228/21 | 18 | 5 | 3.52 | 9.62 | 13.14 | 11.12 | -0.31 | 4,533 |
| 20261228/22 | 15 | 5 | 6.60 | 3.91 | 10.51 | 6.84 | -0.46 | 4,484 |
| 20261228/23 | 14 | 5 | 5.64 | 0.25 | 5.89 | 2.74 | -2.00 | 4,502 |
| 20261229/00 | 14 | 7 | 3.23 | -1.06 | 2.17 | 0.12 | +0.53 | 4,601 |
| 20261229/00 | 14 | 1 | 1.77 | 3.18 | 4.96 | 3.91 | -0.00 | 4,594 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 82.44 | -183.76 | -101.32 |
| Will Variational launch a token by December 31, 2026? | 12.97 | -102.59 | -89.62 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.98 | -95.13 | -79.16 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.81 | -69.58 | -67.77 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.53 | -72.04 | -50.52 |
| Will "Avengers: Doomsday" gross at least $140M on its 2nd weekend? | 17.08 | -65.12 | -48.05 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will the highest temperature in London be 9°C on December 21? | 7.90 | 59.35 | 67.26 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.15 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 11.37 | 58.79 | 70.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 24.03 | 46.86 | 70.89 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.43 | 107.39 | 111.82 |
| Will Paul vs. Doumbe go the distance? | 8.97 | 103.48 | 112.45 |
| Will Doumbe win by KO/TKO/DQ? | 15.82 | 131.92 | 147.75 |