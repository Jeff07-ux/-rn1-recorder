# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 65 (56.1 h of data).
- **Reward:** $880.77 (pessimistic $402.58, optimistic $1,176.92).
- **Fill PnL** (marked to mid): $-309.51 on 2,042 fills, $28,903 traded.
- **Net:** $571.26, pessimistic $93.07. That is about $244 per day (pessimistic $40).
- **Hours with a positive net:** 41 of 65.

- **Open inventory now:** $3,852.91 across 135 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $279.94, pessimistic $-198.25. Inventory at liquidation $3,561.59 against $3,852.91 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +11.43% (pessimistic +1.86%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $275.36 (pessimistic $118.77, optimistic $399.37).
- **Fill PnL** (marked to mid): $-301.37 on 526 fills, $9,564 traded.
- **Net:** $-26.01, pessimistic $-182.60. That is about $-31 per day (pessimistic $-219).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261222/22 | 31 | 36 | 17.70 | -3.81 | 13.89 | 3.96 | -0.95 | 3,679 |
| 20261222/23 | 35 | 44 | 18.40 | -5.43 | 12.97 | 2.92 | -1.39 | 3,686 |
| 20261223/00 | 41 | 26 | 16.52 | -21.24 | -4.73 | -14.00 | -0.71 | 3,630 |
| 20261223/01 | 27 | 19 | 9.72 | -16.17 | -6.45 | -12.35 | -2.36 | 3,692 |
| 20261223/02 | 31 | 4 | 4.09 | -1.94 | 2.15 | -0.22 | -1.47 | 3,754 |
| 20261223/03 | 27 | 0 | 2.85 | 8.59 | 11.45 | 9.81 | +nan | 3,763 |
| 20261223/04 | 31 | 20 | 11.84 | 19.31 | 31.15 | 23.91 | -2.37 | 4,090 |
| 20261223/05 | 23 | 20 | 10.80 | -36.33 | -25.53 | -32.11 | -0.34 | 3,941 |
| 20261223/06 | 27 | 35 | 15.58 | -47.59 | -32.01 | -40.94 | -2.46 | 3,965 |
| 20261223/07 | 32 | 32 | 10.16 | -9.13 | 1.03 | -4.95 | -0.44 | 3,847 |
| 20261223/08 | 34 | 31 | 11.19 | 55.59 | 66.78 | 60.34 | -0.23 | 3,914 |
| 20261223/09 | 26 | 5 | 1.71 | 0.48 | 2.19 | 1.20 | -0.72 | 3,907 |
| 20261223/09 | 31 | 14 | 10.59 | 4.08 | 14.67 | 8.44 | -0.31 | 3,961 |
| 20261223/10 | 30 | 19 | 9.04 | -27.71 | -18.67 | -24.06 | -11.29 | 3,894 |
| 20261223/11 | 37 | 25 | 11.77 | -23.45 | -11.68 | -18.37 | -1.26 | 3,853 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.07 | -130.71 | -116.64 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 18.88 | -51.64 | -32.76 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.78 | -32.67 | -23.90 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 31.17 | 20.12 | 51.29 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Will Variational launch a token by December 31, 2026? | 6.43 | 71.73 | 78.16 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |