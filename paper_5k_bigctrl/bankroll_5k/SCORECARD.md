# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 193 (166.3 h of data).
- **Reward:** $1,773.90 (pessimistic $785.41, optimistic $2,398.95).
- **Fill PnL** (marked to mid): $-999.92 on 4,049 fills, $64,560 traded.
- **Net:** $773.98, pessimistic $-214.51. That is about $112 per day (pessimistic $-31).
- **Hours with a positive net:** 117 of 193.

- **Open inventory now:** $4,419.51 across 176 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $380.97, pessimistic $-607.52. Inventory at liquidation $4,026.50 against $4,419.51 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +15.48% (pessimistic -4.29%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $150.50 (pessimistic $58.16, optimistic $191.48).
- **Fill PnL** (marked to mid): $-134.86 on 500 fills, $10,078 traded.
- **Net:** $15.64, pessimistic $-76.70. That is about $19 per day (pessimistic $-91).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/15 | 27 | 11 | 5.99 | -3.07 | 2.92 | -0.53 | +0.44 | 4,345 |
| 20261226/16 | 25 | 24 | 4.63 | -1.23 | 3.40 | 0.65 | -1.62 | 4,403 |
| 20261226/17 | 26 | 16 | 6.09 | 24.61 | 30.70 | 27.27 | -0.65 | 4,402 |
| 20261226/18 | 23 | 23 | 5.83 | -14.12 | -8.29 | -11.38 | -1.99 | 4,441 |
| 20261226/19 | 23 | 30 | 6.01 | -19.43 | -13.42 | -16.40 | -0.61 | 4,362 |
| 20261226/20 | 22 | 1 | 2.47 | -12.21 | -9.75 | -11.29 | +1.00 | 4,352 |
| 20261226/23 | 26 | 9 | 3.87 | 14.03 | 17.90 | 15.59 | -2.24 | 4,355 |
| 20261227/00 | 22 | 5 | 4.23 | 6.35 | 10.57 | 7.95 | -1.45 | 4,352 |
| 20261227/01 | 20 | 5 | 3.84 | -2.19 | 1.65 | -0.53 | +1.37 | 4,367 |
| 20261227/02 | 23 | 3 | 4.57 | -7.83 | -3.25 | -5.81 | -1.02 | 4,367 |
| 20261227/03 | 23 | 10 | 4.87 | -31.41 | -26.54 | -29.14 | -1.31 | 4,467 |
| 20261227/04 | 25 | 24 | 2.84 | -12.83 | -9.98 | -11.66 | -1.74 | 4,360 |
| 20261227/04 | 22 | 0 | 1.94 | -11.62 | -9.68 | -10.84 | +nan | 4,349 |
| 20261227/05 | 24 | 23 | 5.68 | 23.75 | 29.43 | 25.88 | +0.46 | 4,228 |
| 20261227/06 | 26 | 11 | 7.56 | 1.91 | 9.47 | 5.79 | -0.04 | 4,233 |
| 20261227/07 | 25 | 6 | 5.83 | -0.21 | 5.62 | 2.43 | -0.17 | 4,287 |
| 20261227/08 | 24 | 4 | 7.66 | 16.13 | 23.79 | 21.10 | -4.06 | 4,292 |
| 20261227/09 | 25 | 22 | 4.69 | -37.42 | -32.73 | -35.49 | -3.85 | 4,295 |
| 20261227/09 | 21 | 0 | 0.25 | 0.40 | 0.65 | 0.56 | +nan | 4,295 |
| 20261227/10 | 32 | 36 | 7.73 | 34.90 | 42.63 | 39.32 | -1.36 | 4,252 |
| 20261227/11 | 27 | 46 | 9.73 | -0.73 | 9.00 | 3.60 | -0.84 | 4,290 |
| 20261227/12 | 29 | 43 | 14.24 | 33.32 | 47.56 | 39.55 | +0.31 | 4,350 |
| 20261227/13 | 29 | 36 | 10.76 | 23.14 | 33.89 | 27.29 | +0.68 | 4,402 |
| 20261227/14 | 29 | 38 | 10.38 | 20.10 | 30.48 | 24.16 | +0.50 | 4,220 |
| 20261227/15 | 27 | 19 | 7.92 | 11.62 | 19.55 | 15.27 | +0.50 | 4,300 |
| 20261227/15 | 27 | 25 | 9.81 | -64.46 | -54.64 | -60.43 | -0.68 | 4,309 |
| 20261227/16 | 29 | 34 | 14.67 | -6.84 | 7.83 | -0.30 | +0.07 | 4,209 |
| 20261227/17 | 30 | 34 | 14.57 | 6.52 | 21.09 | 12.97 | -0.04 | 4,245 |
| 20261227/18 | 31 | 55 | 10.11 | -87.99 | -77.88 | -83.98 | -0.06 | 4,222 |
| 20261227/19 | 23 | 64 | 18.56 | -13.00 | 5.56 | -7.68 | -1.80 | 4,439 |
| 20261227/20 | 26 | 41 | 5.17 | 15.03 | 20.21 | 16.96 | -1.92 | 4,369 |
| 20261227/20 | 24 | 3 | 0.83 | -1.24 | -0.41 | -0.93 | +0.42 | 4,388 |
| 20261227/21 | 24 | 21 | 4.36 | 37.24 | 41.60 | 38.79 | -1.21 | 4,351 |
| 20261227/22 | 26 | 28 | 5.31 | 3.96 | 9.27 | 6.08 | -0.28 | 4,322 |
| 20261227/23 | 23 | 17 | 4.82 | -3.67 | 1.16 | -1.81 | -0.84 | 4,344 |
| 20261228/00 | 22 | 17 | 4.54 | -6.64 | -2.09 | -5.14 | -0.07 | 4,400 |
| 20261228/01 | 24 | 10 | 4.43 | 2.05 | 6.49 | 3.60 | +1.11 | 4,391 |
| 20261228/02 | 23 | 6 | 0.81 | 4.69 | 5.50 | 4.98 | +0.09 | 4,457 |
| 20261228/08 | 17 | 23 | 6.95 | -27.74 | -20.79 | -25.30 | -1.05 | 4,502 |
| 20261228/09 | 19 | 19 | 5.31 | -14.86 | -9.55 | -12.66 | -0.66 | 4,644 |
| 20261228/10 | 21 | 13 | 3.46 | 11.33 | 14.79 | 12.53 | +0.08 | 4,518 |
| 20261228/11 | 22 | 20 | 10.96 | 1.40 | 12.36 | 5.52 | -0.61 | 4,507 |
| 20261228/12 | 22 | 10 | 7.87 | 20.76 | 28.63 | 23.87 | -0.88 | 4,508 |
| 20261228/13 | 21 | 7 | 1.74 | -12.58 | -10.83 | -11.92 | -2.19 | 4,400 |
| 20261228/13 | 21 | 2 | 0.99 | 1.32 | 2.31 | 1.74 | +1.00 | 4,405 |
| 20261228/14 | 23 | 5 | 1.90 | -4.36 | -2.47 | -3.61 | -0.41 | 4,465 |
| 20261228/15 | 24 | 14 | 2.82 | 19.38 | 22.19 | 20.57 | -2.52 | 4,536 |
| 20261228/16 | 21 | 13 | 2.59 | -26.79 | -24.20 | -25.82 | +0.46 | 4,420 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.93 | -224.57 | -135.64 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.07 | -130.71 | -116.64 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 29.45 | -70.37 | -40.92 |
| Will Variational launch a token by December 31, 2026? | 12.82 | -52.36 | -39.54 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 12.08 | 47.30 | 59.39 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.65 | 49.07 | 70.72 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 25.36 | 54.75 | 80.11 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |