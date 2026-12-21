# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 22 (19.2 h of data).
- **Reward:** $345.29 (pessimistic $169.13, optimistic $433.13).
- **Fill PnL** (marked to mid): $-100.92 on 1,001 fills, $11,133 traded.
- **Net:** $244.37, pessimistic $68.21. That is about $305 per day (pessimistic $85).
- **Hours with a positive net:** 16 of 22.

- **Open inventory now:** $2,725.02 across 76 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $59.70, pessimistic $-116.46. Inventory at liquidation $2,540.35 against $2,725.02 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +4.89% (pessimistic +1.36%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 30 markets with about $3,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 22 (19.2 h of data).
- **Reward:** $345.29 (pessimistic $169.13, optimistic $433.13).
- **Fill PnL** (marked to mid): $-100.92 on 1,001 fills, $11,133 traded.
- **Net:** $244.37, pessimistic $68.21. That is about $305 per day (pessimistic $85).
- **Hours with a positive net:** 16 of 22.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 23 | 40 | 17.40 | 8.06 | 25.46 | 15.79 | +0.11 | 441 |
| 20261221/02 | 30 | 22 | 15.94 | -14.02 | 1.91 | -7.37 | -2.93 | 661 |
| 20261221/03 | 27 | 33 | 18.99 | 66.19 | 85.18 | 74.53 | -4.08 | 1,027 |
| 20261221/04 | 33 | 23 | 12.21 | -16.31 | -4.10 | -10.80 | -1.69 | 989 |
| 20261221/04 | 38 | 39 | 6.20 | -4.79 | 1.41 | -1.64 | -2.44 | 1,166 |
| 20261221/05 | 38 | 66 | 22.67 | -3.29 | 19.38 | 7.17 | -0.20 | 1,414 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.38 | -85.07 | -70.68 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 18.63 | -49.86 | -31.23 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.41 | -23.05 | -20.64 |
| Will the highest temperature in Atlanta be between 62°F and 63°F on December 21? | 1.87 | -19.36 | -17.50 |
| Will the highest temperature in London be 10°C on December 21? | 1.88 | 29.29 | 31.17 |
| Will the highest temperature in Helsinki be 6°C on December 21? | 7.16 | 29.44 | 36.61 |
| Will the highest temperature in Helsinki be 5°C on December 21? | 7.01 | 31.03 | 38.05 |
| Will Spider-Man die in Avengers: Doomsday? | 5.61 | 35.74 | 41.35 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in London be 9°C on December 21? | 7.16 | 59.15 | 66.31 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |