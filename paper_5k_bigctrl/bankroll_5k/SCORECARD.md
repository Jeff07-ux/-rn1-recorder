# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 136 (117.2 h of data).
- **Reward:** $1,435.39 (pessimistic $642.55, optimistic $1,954.05).
- **Fill PnL** (marked to mid): $-818.18 on 3,025 fills, $46,038 traded.
- **Net:** $617.21, pessimistic $-175.63. That is about $126 per day (pessimistic $-36).
- **Hours with a positive net:** 82 of 136.

- **Open inventory now:** $4,436.98 across 159 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $252.80, pessimistic $-540.04. Inventory at liquidation $4,072.57 against $4,436.98 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +12.34% (pessimistic -3.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $127.31 (pessimistic $53.54, optimistic $183.54).
- **Fill PnL** (marked to mid): $-80.56 on 242 fills, $4,215 traded.
- **Net:** $46.75, pessimistic $-27.02. That is about $54 per day (pessimistic $-31).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/11 | 33 | 13 | 10.18 | -29.28 | -19.10 | -24.86 | -4.52 | 4,027 |
| 20261224/12 | 34 | 15 | 10.75 | -12.82 | -2.06 | -8.20 | +0.25 | 3,904 |
| 20261224/13 | 33 | 10 | 6.56 | -1.18 | 5.37 | 1.43 | +0.14 | 4,012 |
| 20261224/14 | 34 | 15 | 7.81 | 12.63 | 20.44 | 15.87 | -3.10 | 4,013 |
| 20261224/15 | 36 | 14 | 7.24 | -34.71 | -27.48 | -31.64 | -4.23 | 4,089 |
| 20261224/16 | 30 | 10 | 5.37 | 20.83 | 26.20 | 23.33 | -0.53 | 4,079 |
| 20261224/16 | 33 | 16 | 5.75 | 2.02 | 7.78 | 4.05 | +0.52 | 4,163 |
| 20261224/17 | 36 | 28 | 6.91 | -46.56 | -39.64 | -43.50 | -1.62 | 4,051 |
| 20261224/18 | 35 | 18 | 10.46 | 3.65 | 14.11 | 7.97 | +0.91 | 3,966 |
| 20261224/19 | 31 | 13 | 10.78 | -13.88 | -3.10 | -8.97 | -0.76 | 3,971 |
| 20261224/20 | 34 | 16 | 8.96 | 12.40 | 21.36 | 16.18 | -3.43 | 3,920 |
| 20261224/21 | 37 | 15 | 7.33 | -21.26 | -13.93 | -18.17 | -0.84 | 4,021 |
| 20261224/21 | 33 | 11 | 1.18 | 3.05 | 4.23 | 3.58 | -5.18 | 3,972 |
| 20261224/22 | 37 | 26 | 12.09 | -97.99 | -85.90 | -92.25 | -9.37 | 4,024 |
| 20261224/23 | 30 | 17 | 9.84 | 37.19 | 47.03 | 41.23 | -2.87 | 4,172 |
| 20261225/00 | 29 | 5 | 6.82 | -15.92 | -9.10 | -13.04 | -0.54 | 4,139 |
| 20261225/01 | 22 | 26 | 9.01 | -15.85 | -6.84 | -11.94 | -2.80 | 4,236 |
| 20261225/02 | 28 | 20 | 8.67 | -54.03 | -45.35 | -50.17 | -4.30 | 4,213 |
| 20261225/03 | 24 | 3 | 1.97 | 6.72 | 8.69 | 7.63 | -3.86 | 4,215 |
| 20261225/03 | 29 | 3 | 5.89 | 31.16 | 37.05 | 33.52 | -3.86 | 4,242 |
| 20261225/04 | 22 | 11 | 8.81 | -17.71 | -8.90 | -14.43 | -0.15 | 4,140 |
| 20261225/05 | 26 | 4 | 9.27 | 1.86 | 11.13 | 5.79 | -3.33 | 4,210 |
| 20261225/06 | 27 | 37 | 11.82 | 5.22 | 17.04 | 10.19 | -2.60 | 4,274 |
| 20261225/07 | 28 | 14 | 8.78 | -1.45 | 7.33 | 2.37 | -0.94 | 4,155 |
| 20261225/08 | 23 | 19 | 8.81 | -12.01 | -3.20 | -8.36 | +0.72 | 4,184 |
| 20261225/08 | 22 | 7 | 3.39 | 1.44 | 4.83 | 2.90 | +1.02 | 4,321 |
| 20261225/09 | 21 | 19 | 7.72 | -29.84 | -22.12 | -26.84 | -0.68 | 4,379 |
| 20261225/10 | 24 | 9 | 6.72 | 4.59 | 11.32 | 7.79 | -2.19 | 4,428 |
| 20261225/11 | 26 | 7 | 6.61 | 1.50 | 8.11 | 4.22 | -3.42 | 4,418 |
| 20261225/12 | 23 | 9 | 6.59 | 28.42 | 35.01 | 31.26 | -3.97 | 4,355 |
| 20261225/13 | 25 | 0 | 4.13 | -13.32 | -9.18 | -11.64 | +nan | 4,341 |
| 20261225/17 | 16 | 0 | 3.26 | 9.30 | 12.56 | 10.54 | +nan | 4,351 |
| 20261225/18 | 21 | 4 | 5.59 | -4.78 | 0.81 | -2.65 | +1.95 | 4,332 |
| 20261225/19 | 21 | 5 | 5.43 | 9.51 | 14.94 | 12.00 | -0.27 | 4,327 |
| 20261225/20 | 24 | 8 | 4.57 | -15.80 | -11.23 | -14.00 | -0.57 | 4,327 |
| 20261225/21 | 20 | 8 | 4.26 | -21.60 | -17.34 | -19.82 | -4.68 | 4,253 |
| 20261225/22 | 22 | 7 | 5.73 | 35.18 | 40.91 | 37.63 | -3.55 | 4,272 |
| 20261225/22 | 19 | 0 | 0.57 | -0.21 | 0.36 | 0.03 | +nan | 4,271 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.07 | -130.71 | -116.64 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.93 | -187.61 | -98.68 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will Variational launch a token by December 31, 2026? | 12.82 | -52.36 | -39.54 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will 4 Jensen Huang affairs be reported by December 31? | 17.77 | 40.50 | 58.26 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 12.08 | 47.30 | 59.39 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |