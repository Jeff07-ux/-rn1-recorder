# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 174 (150.1 h of data).
- **Reward:** $1,680.49 (pessimistic $751.93, optimistic $2,276.99).
- **Fill PnL** (marked to mid): $-1,006.21 on 3,716 fills, $57,662 traded.
- **Net:** $674.28, pessimistic $-254.28. That is about $108 per day (pessimistic $-41).
- **Hours with a positive net:** 105 of 174.

- **Open inventory now:** $4,222.35 across 170 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $321.31, pessimistic $-607.25. Inventory at liquidation $3,869.38 against $4,222.35 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +13.49% (pessimistic -5.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 31 markets with about $3,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $170.22 (pessimistic $75.56, optimistic $216.23).
- **Fill PnL** (marked to mid): $-83.56 on 489 fills, $8,348 traded.
- **Net:** $86.66, pessimistic $-8.00. That is about $101 per day (pessimistic $-9).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/23 | 24 | 6 | 5.73 | -27.79 | -22.05 | -25.48 | -0.67 | 4,244 |
| 20261226/00 | 23 | 17 | 5.03 | 10.75 | 15.78 | 12.87 | -1.56 | 4,386 |
| 20261226/01 | 26 | 10 | 7.48 | -4.22 | 3.25 | -0.33 | -2.02 | 4,464 |
| 20261226/02 | 25 | 19 | 5.61 | -11.79 | -6.18 | -9.51 | +0.46 | 4,525 |
| 20261226/03 | 26 | 13 | 4.79 | -14.89 | -10.11 | -12.93 | -0.16 | 4,448 |
| 20261226/04 | 25 | 4 | 1.66 | -0.57 | 1.10 | 0.11 | +0.58 | 4,358 |
| 20261226/04 | 26 | 9 | 4.10 | -13.90 | -9.79 | -12.18 | -0.74 | 4,309 |
| 20261226/05 | 23 | 21 | 7.59 | -5.58 | 2.02 | -2.41 | -0.23 | 4,240 |
| 20261226/06 | 26 | 8 | 6.26 | 12.16 | 18.41 | 14.68 | +0.69 | 4,325 |
| 20261226/07 | 20 | 33 | 5.68 | -17.14 | -11.46 | -14.89 | -1.24 | 4,437 |
| 20261226/08 | 22 | 14 | 6.57 | -40.52 | -33.95 | -37.69 | -0.83 | 4,381 |
| 20261226/09 | 22 | 10 | 4.45 | -25.73 | -21.28 | -24.03 | -0.81 | 4,349 |
| 20261226/09 | 22 | 4 | 1.65 | 8.02 | 9.66 | 8.71 | +0.15 | 4,358 |
| 20261226/10 | 24 | 4 | 7.35 | 12.75 | 20.10 | 17.14 | -7.18 | 4,349 |
| 20261226/11 | 24 | 7 | 6.27 | -0.25 | 6.02 | 2.41 | -0.61 | 4,390 |
| 20261226/12 | 24 | 7 | 6.07 | -8.94 | -2.87 | -6.06 | +0.07 | 4,422 |
| 20261226/13 | 20 | 27 | 5.96 | -12.64 | -6.68 | -10.16 | -1.60 | 4,332 |
| 20261226/14 | 28 | 22 | 7.19 | -4.94 | 2.25 | -1.91 | -0.10 | 4,331 |
| 20261226/15 | 22 | 3 | 0.82 | -18.98 | -18.16 | -18.68 | -1.86 | 4,360 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.93 | -224.57 | -135.64 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.07 | -130.71 | -116.64 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 17.25 | -58.76 | -41.52 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 29.45 | -70.37 | -40.92 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 12.08 | 47.30 | 59.39 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.13 | 56.15 | 76.28 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |