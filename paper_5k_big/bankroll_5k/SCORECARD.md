# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 54 (47.2 h of data).
- **Reward:** $791.77 (pessimistic $365.32, optimistic $1,043.42).
- **Fill PnL** (marked to mid): $-235.09 on 1,834 fills, $25,902 traded.
- **Net:** $556.67, pessimistic $130.23. That is about $283 per day (pessimistic $66).
- **Hours with a positive net:** 36 of 54.

- **Open inventory now:** $3,629.59 across 128 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $304.16, pessimistic $-122.28. Inventory at liquidation $3,377.08 against $3,629.59 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +11.13% (pessimistic +2.60%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 27 markets with about $3,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $330.66 (pessimistic $144.81, optimistic $457.41).
- **Fill PnL** (marked to mid): $-121.97 on 682 fills, $12,696 traded.
- **Net:** $208.69, pessimistic $22.85. That is about $236 per day (pessimistic $26).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/06 | 32 | 59 | 17.29 | -24.16 | -6.87 | -15.21 | -1.57 | 1,759 |
| 20261221/07 | 32 | 81 | 19.09 | -6.47 | 12.62 | 2.57 | -1.97 | 1,687 |
| 20261221/08 | 28 | 50 | 14.62 | -64.75 | -50.13 | -58.10 | -1.76 | 1,839 |
| 20261221/09 | 29 | 26 | 19.84 | -11.12 | 8.71 | 0.24 | +0.08 | 1,936 |
| 20261221/10 | 21 | 2 | 1.23 | 10.52 | 11.75 | 11.09 | -1.00 | 1,952 |
| 20261221/10 | 40 | 37 | 24.24 | -27.11 | -2.87 | -13.38 | -1.51 | 2,070 |
| 20261221/11 | 24 | 22 | 13.66 | 29.72 | 43.39 | 36.31 | -1.63 | 2,152 |
| 20261221/12 | 31 | 44 | 17.05 | -6.56 | 10.49 | 3.11 | +0.07 | 2,148 |
| 20261221/13 | 33 | 105 | 16.77 | -10.03 | 6.73 | -1.76 | -0.70 | 2,335 |
| 20261221/14 | 31 | 54 | 20.88 | -18.18 | 2.70 | -8.68 | -0.44 | 2,467 |
| 20261221/15 | 24 | 16 | 11.80 | 9.01 | 20.82 | 14.27 | -1.86 | 2,419 |
| 20261221/15 | 30 | 21 | 10.62 | -185.56 | -174.95 | -179.39 | +0.40 | 2,459 |
| 20261221/16 | 31 | 48 | 15.74 | 9.44 | 25.18 | 16.34 | -5.84 | 2,372 |
| 20261221/17 | 30 | 46 | 21.96 | -51.01 | -29.05 | -40.05 | -1.74 | 2,339 |
| 20261221/18 | 29 | 56 | 12.12 | 114.36 | 126.48 | 120.43 | -0.58 | 2,496 |
| 20261221/19 | 30 | 111 | 14.97 | 95.16 | 110.14 | 102.74 | -1.30 | 2,725 |
| 20261221/20 | 29 | 41 | 19.71 | 2.10 | 21.81 | 12.29 | -1.19 | 2,659 |
| 20261221/23 | 21 | 8 | 10.13 | -37.86 | -27.73 | -34.03 | -1.43 | 2,606 |
| 20261222/00 | 28 | 30 | 17.28 | -54.00 | -36.72 | -46.81 | -3.15 | 2,756 |
| 20261222/01 | 28 | 18 | 17.31 | -6.58 | 10.73 | 1.00 | -1.71 | 2,767 |
| 20261222/02 | 24 | 18 | 18.06 | 3.19 | 21.25 | 11.25 | -0.44 | 2,863 |
| 20261222/03 | 27 | 17 | 21.66 | -38.97 | -17.32 | -29.16 | -3.57 | 2,904 |
| 20261222/04 | 23 | 7 | 7.38 | 85.93 | 93.31 | 88.72 | -2.29 | 3,027 |
| 20261222/04 | 26 | 12 | 4.28 | 34.00 | 38.28 | 35.91 | -0.11 | 3,045 |
| 20261222/05 | 29 | 78 | 15.63 | -42.71 | -27.08 | -35.74 | -3.81 | 3,184 |
| 20261222/06 | 29 | 40 | 23.25 | 135.89 | 159.13 | 145.98 | -0.35 | 3,341 |
| 20261222/07 | 22 | 8 | 11.09 | 43.88 | 54.97 | 48.43 | -2.16 | 3,378 |
| 20261222/08 | 23 | 19 | 13.10 | 4.36 | 17.47 | 8.93 | -1.59 | 3,421 |
| 20261222/09 | 22 | 18 | 8.20 | -0.48 | 7.72 | 2.58 | -1.12 | 3,411 |
| 20261222/10 | 19 | 4 | 2.49 | 2.36 | 4.86 | 3.41 | -0.06 | 3,375 |
| 20261222/10 | 26 | 47 | 12.29 | 18.35 | 30.64 | 23.62 | -1.50 | 3,560 |
| 20261222/11 | 23 | 38 | 12.29 | -29.12 | -16.83 | -23.08 | -0.21 | 3,620 |
| 20261222/12 | 30 | 20 | 16.35 | -14.42 | 1.93 | -6.55 | -0.60 | 3,646 |
| 20261222/13 | 30 | 50 | 15.25 | -44.94 | -29.69 | -37.68 | -1.38 | 3,710 |
| 20261222/14 | 33 | 38 | 14.76 | 47.72 | 62.48 | 54.61 | -0.68 | 3,592 |
| 20261222/15 | 26 | 11 | 10.63 | -29.03 | -18.40 | -23.93 | +1.73 | 3,623 |
| 20261222/15 | 32 | 12 | 7.26 | 21.02 | 28.28 | 24.09 | -3.42 | 3,720 |
| 20261222/16 | 35 | 44 | 17.59 | -13.34 | 4.25 | -6.07 | -1.45 | 3,693 |
| 20261222/17 | 36 | 22 | 19.75 | -32.97 | -13.21 | -23.51 | -0.96 | 3,589 |
| 20261222/18 | 37 | 30 | 16.23 | -54.01 | -37.78 | -47.24 | -3.68 | 3,615 |
| 20261222/19 | 35 | 37 | 15.20 | -62.19 | -46.99 | -55.45 | -3.11 | 3,578 |
| 20261222/20 | 34 | 13 | 14.99 | -5.17 | 9.82 | 1.34 | +0.08 | 3,536 |
| 20261222/20 | 35 | 1 | 0.35 | -0.89 | -0.54 | -0.73 | +1.25 | 3,533 |
| 20261222/21 | 37 | 36 | 15.47 | -10.43 | 5.03 | -3.21 | -1.43 | 3,622 |
| 20261222/22 | 33 | 40 | 20.29 | -10.50 | 9.79 | -2.81 | -1.18 | 3,651 |
| 20261222/23 | 36 | 39 | 18.33 | -4.36 | 13.97 | 3.92 | -0.80 | 3,563 |
| 20261223/00 | 42 | 23 | 18.37 | -14.72 | 3.66 | -6.35 | -0.40 | 3,434 |
| 20261223/01 | 27 | 14 | 11.49 | -26.27 | -14.78 | -21.73 | -1.52 | 3,630 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 12.95 | -98.45 | -85.50 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 8.89 | -51.43 | -42.53 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 18.88 | -51.64 | -32.76 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 31.17 | 20.12 | 51.29 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will Variational launch a token by December 31, 2026? | 5.74 | 60.48 | 66.22 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |