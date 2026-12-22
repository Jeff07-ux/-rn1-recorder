# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 50 (43.2 h of data).
- **Reward:** $718.80 (pessimistic $334.28, optimistic $946.26).
- **Fill PnL** (marked to mid): $-204.77 on 1,712 fills, $23,127 traded.
- **Net:** $514.03, pessimistic $129.51. That is about $285 per day (pessimistic $72).
- **Hours with a positive net:** 32 of 50.

- **Open inventory now:** $3,746.00 across 125 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $174.79, pessimistic $-209.73. Inventory at liquidation $3,406.76 against $3,746.00 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +10.28% (pessimistic +2.59%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $309.07 (pessimistic $136.35, optimistic $426.71).
- **Fill PnL** (marked to mid): $-7.50 on 614 fills, $10,939 traded.
- **Net:** $301.57, pessimistic $128.85. That is about $357 per day (pessimistic $153).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261222/10 | 26 | 54 | 12.06 | 20.05 | 32.11 | 25.23 | -1.10 | 3,678 |
| 20261222/11 | 23 | 34 | 11.80 | -36.41 | -24.60 | -30.69 | -0.16 | 3,638 |
| 20261222/12 | 30 | 20 | 16.60 | -13.50 | 3.10 | -5.58 | -0.60 | 3,634 |
| 20261222/13 | 30 | 49 | 15.85 | -50.48 | -34.63 | -42.82 | -1.20 | 3,786 |
| 20261222/14 | 33 | 40 | 14.22 | 42.03 | 56.25 | 48.56 | -0.71 | 3,764 |
| 20261222/15 | 25 | 11 | 9.79 | -26.66 | -16.87 | -22.19 | +1.73 | 3,797 |
| 20261222/15 | 31 | 10 | 6.60 | 26.34 | 32.94 | 29.15 | -4.35 | 3,825 |
| 20261222/16 | 35 | 35 | 17.21 | -20.04 | -2.83 | -12.80 | -2.62 | 3,713 |
| 20261222/17 | 36 | 25 | 20.54 | -33.58 | -13.04 | -23.75 | -0.97 | 3,638 |
| 20261222/18 | 36 | 25 | 15.91 | -46.13 | -30.22 | -39.36 | -3.51 | 3,675 |
| 20261222/19 | 35 | 40 | 14.50 | -77.86 | -63.36 | -71.58 | -3.01 | 3,651 |
| 20261222/20 | 33 | 12 | 13.49 | -6.63 | 6.86 | -0.61 | +0.08 | 3,550 |
| 20261222/20 | 33 | 1 | 0.31 | -0.78 | -0.47 | -0.63 | +1.25 | 3,548 |
| 20261222/21 | 36 | 37 | 15.03 | -11.29 | 3.75 | -4.38 | -1.40 | 3,746 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 11.78 | -99.04 | -87.26 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 18.88 | -51.64 | -32.76 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 9.20 | -34.36 | -25.16 |
| Will the highest temperature in London be 10°C on December 21? | 2.41 | 43.76 | 46.17 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 31.17 | 20.12 | 51.29 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |