# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 148 (127.4 h of data).
- **Reward:** $1,461.95 (pessimistic $655.20, optimistic $1,974.53).
- **Fill PnL** (marked to mid): $-728.37 on 3,086 fills, $48,259 traded.
- **Net:** $733.58, pessimistic $-73.17. That is about $138 per day (pessimistic $-14).
- **Hours with a positive net:** 87 of 148.

- **Open inventory now:** $4,446.18 across 163 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $374.67, pessimistic $-432.08. Inventory at liquidation $4,087.27 against $4,446.18 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +14.67% (pessimistic -1.46%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $102.53 (pessimistic $45.08, optimistic $148.46).
- **Fill PnL** (marked to mid): $-156.84 on 266 fills, $5,205 traded.
- **Net:** $-54.31, pessimistic $-111.77. That is about $-64 per day (pessimistic $-132).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/21 | 37 | 12 | 7.19 | -13.63 | -6.43 | -10.76 | -0.56 | 4,019 |
| 20261224/21 | 34 | 11 | 1.08 | 2.01 | 3.09 | 2.48 | -4.98 | 3,978 |
| 20261224/22 | 38 | 29 | 9.60 | 194.68 | 204.29 | 199.08 | -6.97 | 4,367 |
| 20261224/23 | 28 | 12 | 4.98 | -8.51 | -3.54 | -6.51 | -3.20 | 4,453 |
| 20261225/00 | 28 | 3 | 6.33 | -62.75 | -56.42 | -60.26 | -4.30 | 4,414 |
| 20261225/01 | 21 | 3 | 5.15 | 1.21 | 6.36 | 3.37 | -0.99 | 4,340 |
| 20261225/02 | 26 | 18 | 6.87 | -31.66 | -24.79 | -28.54 | -5.66 | 4,218 |
| 20261225/03 | 22 | 3 | 1.88 | 0.12 | 2.00 | 1.09 | -3.86 | 4,254 |
| 20261225/03 | 27 | 6 | 4.58 | 26.82 | 31.40 | 28.59 | -7.50 | 4,302 |
| 20261225/04 | 20 | 5 | 5.63 | -20.02 | -14.39 | -17.82 | +1.00 | 4,266 |
| 20261225/05 | 24 | 3 | 6.76 | -9.17 | -2.40 | -6.36 | -2.61 | 4,416 |
| 20261225/06 | 25 | 17 | 8.97 | 11.41 | 20.38 | 14.87 | -2.70 | 4,436 |
| 20261225/07 | 23 | 9 | 6.47 | -1.74 | 4.73 | 0.84 | -0.76 | 4,336 |
| 20261225/08 | 21 | 10 | 6.88 | -12.81 | -5.93 | -10.04 | +1.33 | 4,281 |
| 20261225/08 | 21 | 7 | 2.68 | 4.56 | 7.24 | 5.59 | +1.02 | 4,449 |
| 20261225/09 | 21 | 17 | 7.30 | -18.93 | -11.63 | -16.11 | -0.93 | 4,501 |
| 20261225/10 | 22 | 3 | 6.62 | -7.39 | -0.77 | -4.24 | -3.09 | 4,495 |
| 20261225/11 | 25 | 4 | 5.68 | 1.22 | 6.89 | 3.57 | -3.69 | 4,464 |
| 20261225/12 | 21 | 11 | 6.38 | 5.46 | 11.85 | 8.12 | -3.47 | 4,531 |
| 20261225/13 | 22 | 1 | 3.50 | -12.67 | -9.17 | -11.22 | -1.80 | 4,518 |
| 20261225/17 | 15 | 0 | 2.40 | 23.57 | 25.97 | 24.51 | +nan | 4,542 |
| 20261225/18 | 18 | 9 | 5.03 | -4.07 | 0.96 | -1.87 | -3.69 | 4,594 |
| 20261225/19 | 19 | 1 | 2.88 | 10.72 | 13.60 | 11.89 | -1.50 | 4,621 |
| 20261225/20 | 21 | 10 | 3.36 | -7.07 | -3.71 | -5.79 | -0.15 | 4,470 |
| 20261225/21 | 17 | 14 | 3.93 | -38.22 | -34.29 | -36.61 | -5.88 | 4,504 |
| 20261225/22 | 20 | 4 | 5.16 | 5.41 | 10.57 | 7.56 | -3.74 | 4,546 |
| 20261225/22 | 17 | 0 | 0.52 | 0.18 | 0.70 | 0.40 | +nan | 4,547 |
| 20261225/23 | 21 | 13 | 5.13 | 1.45 | 6.58 | 3.49 | +0.48 | 4,431 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 84.29 | -203.67 | -119.38 |
| Will Variational launch a token by December 31, 2026? | 11.61 | -128.16 | -116.56 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.47 | -100.23 | -84.76 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.77 | -69.58 | -67.81 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.26 | -78.28 | -56.02 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.16 | -72.04 | -55.88 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will "Avengers: Doomsday" gross at least $130M on its 2nd weekend? | 30.94 | 34.40 | 65.34 |
| Will 4 Jensen Huang affairs be reported by December 31? | 18.05 | 47.99 | 66.04 |
| Will the highest temperature in London be 9°C on December 21? | 7.77 | 59.35 | 67.13 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.16 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.41 | 107.39 | 111.80 |
| Will Doumbe win by KO/TKO/DQ? | 16.17 | 151.61 | 167.78 |