# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 157 (135.0 h of data).
- **Reward:** $1,494.30 (pessimistic $672.54, optimistic $2,011.25).
- **Fill PnL** (marked to mid): $-459.26 on 3,204 fills, $50,608 traded.
- **Net:** $1,035.04, pessimistic $213.28. That is about $184 per day (pessimistic $38).
- **Hours with a positive net:** 102 of 157.

- **Open inventory now:** $4,462.16 across 159 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $710.83, pessimistic $-110.93. Inventory at liquidation $4,137.95 against $4,462.16 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +20.70% (pessimistic +4.27%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 17 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $84.88 (pessimistic $35.79, optimistic $120.05).
- **Fill PnL** (marked to mid): $-13.51 on 245 fills, $4,090 traded.
- **Net:** $71.37, pessimistic $22.28. That is about $83 per day (pessimistic $26).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/02 | 24 | 27 | 6.82 | -53.49 | -46.67 | -50.27 | -5.02 | 4,443 |
| 20261225/03 | 23 | 3 | 1.48 | 10.31 | 11.79 | 10.89 | -3.86 | 4,448 |
| 20261225/03 | 26 | 3 | 5.06 | 24.25 | 29.32 | 26.20 | -3.86 | 4,468 |
| 20261225/04 | 20 | 7 | 5.48 | -10.14 | -4.67 | -8.12 | +0.89 | 4,298 |
| 20261225/05 | 25 | 5 | 5.03 | 13.06 | 18.09 | 15.14 | -2.21 | 4,424 |
| 20261225/06 | 25 | 10 | 3.96 | 9.96 | 13.92 | 11.45 | -1.49 | 4,413 |
| 20261225/07 | 23 | 8 | 3.76 | -7.88 | -4.12 | -6.39 | -0.65 | 4,299 |
| 20261225/08 | 22 | 9 | 5.17 | -17.58 | -12.42 | -15.74 | +1.38 | 4,305 |
| 20261225/08 | 20 | 7 | 1.96 | 3.98 | 5.94 | 4.78 | +1.02 | 4,428 |
| 20261225/09 | 21 | 16 | 3.94 | -12.92 | -8.97 | -11.30 | -1.54 | 4,481 |
| 20261225/10 | 24 | 7 | 8.63 | 1.14 | 9.77 | 5.15 | -2.61 | 4,483 |
| 20261225/11 | 24 | 6 | 4.77 | 2.79 | 7.56 | 4.68 | -1.51 | 4,469 |
| 20261225/12 | 20 | 12 | 5.11 | 1.29 | 6.40 | 3.29 | -3.48 | 4,499 |
| 20261225/13 | 20 | 0 | 2.81 | -15.59 | -12.78 | -14.44 | +nan | 4,483 |
| 20261225/17 | 16 | 0 | 1.86 | 2.77 | 4.63 | 3.46 | +nan | 4,486 |
| 20261225/18 | 19 | 7 | 4.33 | -6.06 | -1.73 | -4.41 | -6.93 | 4,499 |
| 20261225/19 | 20 | 4 | 4.14 | 3.16 | 7.29 | 4.97 | -0.28 | 4,487 |
| 20261225/20 | 22 | 8 | 1.85 | 4.13 | 5.99 | 4.89 | +0.02 | 4,453 |
| 20261225/21 | 18 | 5 | 1.63 | -26.40 | -24.77 | -25.76 | +0.19 | 4,434 |
| 20261225/22 | 21 | 8 | 4.91 | 5.17 | 10.08 | 7.25 | -3.25 | 4,477 |
| 20261225/22 | 18 | 0 | 0.37 | 0.61 | 0.98 | 0.77 | +nan | 4,477 |
| 20261225/23 | 22 | 6 | 2.95 | 5.12 | 8.07 | 6.28 | +0.23 | 4,428 |
| 20261226/00 | 21 | 11 | 2.52 | -4.55 | -2.03 | -3.51 | -1.35 | 4,547 |
| 20261226/01 | 22 | 1 | 3.89 | 1.10 | 4.99 | 2.62 | -0.50 | 4,554 |
| 20261226/02 | 21 | 18 | 3.15 | -3.63 | -0.47 | -2.29 | +0.74 | 4,628 |
| 20261226/03 | 22 | 10 | 2.49 | -7.68 | -5.19 | -6.67 | -2.13 | 4,637 |
| 20261226/04 | 19 | 4 | 1.04 | 2.24 | 3.29 | 2.69 | +0.58 | 4,551 |
| 20261226/04 | 21 | 10 | 3.22 | -15.25 | -12.02 | -13.83 | -0.84 | 4,477 |
| 20261226/05 | 19 | 12 | 2.97 | 0.09 | 3.06 | 1.23 | -0.26 | 4,353 |
| 20261226/06 | 21 | 8 | 3.86 | 11.82 | 15.68 | 13.43 | +0.69 | 4,441 |
| 20261226/07 | 16 | 26 | 4.43 | -10.20 | -5.77 | -8.46 | -1.43 | 4,556 |
| 20261226/08 | 18 | 4 | 5.24 | -18.17 | -12.93 | -15.92 | -2.32 | 4,553 |
| 20261226/09 | 17 | 7 | 1.47 | -10.30 | -8.84 | -9.77 | -0.36 | 4,475 |
| 20261226/09 | 18 | 7 | 1.29 | 7.66 | 8.95 | 8.17 | +0.68 | 4,480 |
| 20261226/10 | 19 | 3 | 5.08 | 4.29 | 9.37 | 6.41 | -6.00 | 4,364 |
| 20261226/11 | 19 | 8 | 4.52 | 4.41 | 8.93 | 6.47 | -0.71 | 4,416 |
| 20261226/12 | 18 | 3 | 4.62 | -2.94 | 1.68 | -0.76 | +1.06 | 4,513 |
| 20261226/13 | 15 | 11 | 2.76 | -4.30 | -1.54 | -3.21 | -0.11 | 4,499 |
| 20261226/14 | 23 | 30 | 6.18 | -3.81 | 2.37 | -1.24 | -0.42 | 4,427 |
| 20261226/15 | 17 | 1 | 0.61 | 4.72 | 5.34 | 4.94 | +2.50 | 4,427 |
| 20261226/15 | 21 | 12 | 4.47 | -1.55 | 2.92 | 0.32 | -0.04 | 4,406 |
| 20261226/16 | 18 | 23 | 2.80 | -0.83 | 1.97 | 0.22 | -1.42 | 4,518 |
| 20261226/17 | 19 | 8 | 4.81 | 15.27 | 20.08 | 17.37 | -1.17 | 4,494 |
| 20261226/18 | 18 | 11 | 4.59 | -9.54 | -4.95 | -7.37 | +0.34 | 4,473 |
| 20261226/19 | 16 | 18 | 4.10 | 9.44 | 13.54 | 11.20 | +0.93 | 4,459 |
| 20261226/20 | 17 | 3 | 2.29 | -7.60 | -5.31 | -6.68 | +0.31 | 4,470 |
| 20261226/23 | 18 | 2 | 2.17 | 5.11 | 7.28 | 5.95 | +2.00 | 4,468 |
| 20261227/00 | 17 | 6 | 6.71 | 17.23 | 23.93 | 20.09 | +0.64 | 4,462 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 82.05 | -177.69 | -95.64 |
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
| Will 4 Jensen Huang affairs be reported by December 31? | 20.21 | 50.66 | 70.87 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.43 | 107.39 | 111.82 |
| Will Paul vs. Doumbe go the distance? | 8.97 | 103.48 | 112.45 |
| Will Doumbe win by KO/TKO/DQ? | 15.82 | 131.92 | 147.75 |