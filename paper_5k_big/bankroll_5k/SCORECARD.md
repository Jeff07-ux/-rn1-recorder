# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 174 (150.1 h of data).
- **Reward:** $1,613.34 (pessimistic $716.72, optimistic $2,169.46).
- **Fill PnL** (marked to mid): $-533.55 on 3,663 fills, $56,542 traded.
- **Net:** $1,079.78, pessimistic $183.16. That is about $173 per day (pessimistic $29).
- **Hours with a positive net:** 115 of 174.

- **Open inventory now:** $4,275.40 across 172 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $754.58, pessimistic $-142.04. Inventory at liquidation $3,950.20 against $4,275.40 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +21.60% (pessimistic +3.66%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 27 markets with about $3,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $140.70 (pessimistic $57.73, optimistic $169.93).
- **Fill PnL** (marked to mid): $-94.77 on 435 fills, $7,467 traded.
- **Net:** $45.93, pessimistic $-37.03. That is about $53 per day (pessimistic $-43).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261227/06 | 22 | 7 | 5.13 | 8.67 | 13.80 | 10.63 | +0.40 | 4,224 |
| 20261227/07 | 22 | 2 | 4.69 | -3.82 | 0.87 | -1.65 | +2.15 | 4,216 |
| 20261227/08 | 23 | 2 | 6.65 | 9.98 | 16.63 | 13.35 | -1.05 | 4,214 |
| 20261227/09 | 22 | 26 | 5.53 | -20.38 | -14.85 | -17.96 | -4.25 | 4,351 |
| 20261227/09 | 18 | 0 | 0.28 | 0.00 | 0.28 | 0.17 | +nan | 4,351 |
| 20261227/10 | 30 | 23 | 5.57 | 6.86 | 12.43 | 9.32 | -0.94 | 4,314 |
| 20261227/11 | 25 | 49 | 7.38 | 13.61 | 20.99 | 16.68 | +0.14 | 4,323 |
| 20261227/12 | 26 | 48 | 13.37 | 23.39 | 36.76 | 28.93 | +0.39 | 4,269 |
| 20261227/13 | 25 | 32 | 8.66 | -2.90 | 5.76 | 0.54 | +0.95 | 4,223 |
| 20261227/14 | 27 | 30 | 8.81 | 20.22 | 29.03 | 23.93 | +0.03 | 4,197 |
| 20261227/15 | 23 | 22 | 7.67 | 14.37 | 22.04 | 17.86 | -0.06 | 4,257 |
| 20261227/15 | 24 | 24 | 8.81 | -55.21 | -46.40 | -51.55 | -0.33 | 4,334 |
| 20261227/16 | 26 | 34 | 12.66 | -21.29 | -8.63 | -15.69 | +0.22 | 4,236 |
| 20261227/17 | 25 | 22 | 8.80 | 19.75 | 28.56 | 22.90 | -0.51 | 4,228 |
| 20261227/18 | 27 | 55 | 9.13 | -83.68 | -74.55 | -79.85 | +0.41 | 4,275 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.16 | -130.71 | -116.55 |
| Will Variational launch a token by December 31, 2026? | 12.86 | -94.33 | -81.47 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 77.51 | -133.66 | -56.16 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 20.51 | -69.64 | -49.13 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Will 4 Jensen Huang affairs be reported by December 31? | 22.98 | 48.06 | 71.04 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |
| Will Paul vs. Doumbe go the distance? | 11.09 | 119.42 | 130.51 |
| Will Doumbe win by KO/TKO/DQ? | 17.25 | 183.84 | 201.09 |