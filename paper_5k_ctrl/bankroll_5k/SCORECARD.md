# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 130 (111.3 h of data).
- **Reward:** $1,400.07 (pessimistic $633.02, optimistic $1,877.37).
- **Fill PnL** (marked to mid): $-447.41 on 2,941 fills, $46,109 traded.
- **Net:** $952.65, pessimistic $185.61. That is about $205 per day (pessimistic $40).
- **Hours with a positive net:** 85 of 130.

- **Open inventory now:** $4,477.25 across 156 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $633.79, pessimistic $-133.25. Inventory at liquidation $4,158.39 against $4,477.25 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.05% (pessimistic +3.71%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $101.62 (pessimistic $41.57, optimistic $147.90).
- **Fill PnL** (marked to mid): $-141.78 on 197 fills, $3,257 traded.
- **Net:** $-40.16, pessimistic $-100.21. That is about $-46 per day (pessimistic $-116).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/23 | 32 | 12 | 11.68 | 25.32 | 37.00 | 30.58 | -2.45 | 3,836 |
| 20261224/00 | 30 | 13 | 15.09 | -33.72 | -18.63 | -26.32 | +0.99 | 3,742 |
| 20261224/01 | 28 | 8 | 5.83 | 3.06 | 8.89 | 5.61 | -0.29 | 3,824 |
| 20261224/01 | 32 | 10 | 8.57 | 10.99 | 19.57 | 14.75 | -3.21 | 3,691 |
| 20261224/02 | 33 | 12 | 12.03 | -24.69 | -12.66 | -19.10 | -1.29 | 3,871 |
| 20261224/03 | 35 | 1 | 12.25 | -3.46 | 8.80 | 1.81 | +1.00 | 3,851 |
| 20261224/04 | 34 | 15 | 12.14 | -2.86 | 9.28 | 2.84 | -0.88 | 3,878 |
| 20261224/05 | 33 | 32 | 10.20 | 15.41 | 25.62 | 19.90 | -1.55 | 3,856 |
| 20261224/06 | 35 | 8 | 8.60 | 9.10 | 17.71 | 12.78 | +0.99 | 3,913 |
| 20261224/10 | 26 | 0 | 0.27 | 7.49 | 7.76 | 7.59 | +nan | 3,921 |
| 20261224/11 | 34 | 16 | 9.44 | -23.21 | -13.77 | -19.13 | -2.94 | 3,881 |
| 20261224/12 | 34 | 17 | 10.90 | -8.87 | 2.03 | -4.07 | +0.27 | 3,778 |
| 20261224/13 | 32 | 15 | 5.42 | 6.01 | 11.43 | 8.21 | +0.74 | 3,943 |
| 20261224/14 | 33 | 12 | 7.99 | 19.29 | 27.27 | 22.76 | -3.86 | 3,803 |
| 20261224/15 | 35 | 17 | 8.31 | -34.91 | -26.60 | -31.42 | -3.16 | 3,964 |
| 20261224/16 | 32 | 19 | 4.95 | -2.64 | 2.32 | -0.30 | -0.74 | 3,890 |
| 20261224/16 | 33 | 22 | 7.48 | 14.57 | 22.04 | 17.51 | +0.46 | 3,865 |
| 20261224/17 | 36 | 38 | 9.24 | -48.52 | -39.28 | -44.56 | -3.93 | 3,980 |
| 20261224/18 | 37 | 16 | 9.46 | -5.05 | 4.41 | -1.04 | +0.89 | 4,002 |
| 20261224/19 | 33 | 9 | 10.52 | -47.49 | -36.97 | -42.94 | -1.52 | 4,051 |
| 20261224/20 | 35 | 15 | 8.32 | -0.28 | 8.04 | 3.11 | -1.14 | 4,040 |
| 20261224/21 | 36 | 15 | 7.66 | -2.14 | 5.51 | 1.00 | -0.66 | 4,019 |
| 20261224/21 | 33 | 13 | 1.13 | -9.18 | -8.05 | -8.71 | -5.04 | 4,012 |
| 20261224/22 | 37 | 31 | 10.14 | 201.35 | 211.49 | 205.97 | -10.95 | 4,371 |
| 20261224/23 | 28 | 15 | 6.08 | 5.44 | 11.52 | 7.86 | -2.93 | 4,596 |
| 20261225/00 | 26 | 6 | 6.42 | -70.23 | -63.82 | -67.68 | -3.31 | 4,548 |
| 20261225/01 | 21 | 24 | 6.05 | -9.55 | -3.50 | -6.88 | -3.51 | 4,514 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 12.97 | -102.59 | -89.62 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 80.11 | -167.07 | -86.95 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.98 | -95.13 | -79.16 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.81 | -69.58 | -67.77 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" gross at least $140M on its 2nd weekend? | 17.05 | -69.04 | -51.99 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.53 | -72.04 | -50.52 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will 4 Jensen Huang affairs be reported by December 31? | 18.44 | 45.33 | 63.76 |
| Will the highest temperature in London be 9°C on December 21? | 7.90 | 59.35 | 67.26 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.15 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 11.37 | 58.79 | 70.16 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.43 | 107.39 | 111.82 |
| Will Paul vs. Doumbe go the distance? | 8.97 | 103.48 | 112.45 |
| Will Doumbe win by KO/TKO/DQ? | 15.82 | 131.92 | 147.75 |