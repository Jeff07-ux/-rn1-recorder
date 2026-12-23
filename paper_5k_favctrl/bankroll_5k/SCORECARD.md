# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 71 (61.2 h of data).
- **Reward:** $949.95 (pessimistic $434.16, optimistic $1,260.07).
- **Fill PnL** (marked to mid): $-445.79 on 2,154 fills, $30,427 traded.
- **Net:** $504.17, pessimistic $-11.62. That is about $198 per day (pessimistic $-5).
- **Hours with a positive net:** 44 of 71.

- **Open inventory now:** $3,779.55 across 140 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $208.03, pessimistic $-307.76. Inventory at liquidation $3,483.41 against $3,779.55 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +10.08% (pessimistic -0.23%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $268.25 (pessimistic $117.82, optimistic $378.48).
- **Fill PnL** (marked to mid): $-352.89 on 520 fills, $9,055 traded.
- **Net:** $-84.64, pessimistic $-235.06. That is about $-102 per day (pessimistic $-283).
- **Hours with a positive net:** 9 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/20 | 28 | 39 | 19.15 | 2.71 | 21.86 | 12.68 | -1.22 | 2,768 |
| 20261221/23 | 19 | 6 | 7.31 | -25.69 | -18.39 | -22.89 | -1.62 | 2,710 |
| 20261222/00 | 27 | 27 | 17.20 | -33.21 | -16.01 | -26.06 | -2.51 | 2,844 |
| 20261222/01 | 26 | 18 | 16.72 | -16.09 | 0.63 | -8.72 | -1.71 | 2,924 |
| 20261222/02 | 22 | 13 | 14.60 | -7.64 | 6.96 | -0.94 | -1.16 | 2,967 |
| 20261222/03 | 26 | 13 | 21.34 | -16.03 | 5.32 | -7.00 | -0.85 | 2,933 |
| 20261222/04 | 23 | 7 | 7.42 | 45.65 | 53.07 | 48.45 | -2.29 | 3,015 |
| 20261222/04 | 26 | 12 | 4.30 | 26.28 | 30.58 | 28.19 | -0.11 | 3,025 |
| 20261222/05 | 29 | 78 | 15.61 | -41.16 | -25.55 | -34.20 | -3.81 | 3,166 |
| 20261222/06 | 29 | 41 | 23.09 | 135.48 | 158.57 | 145.43 | -0.35 | 3,401 |
| 20261222/07 | 22 | 8 | 11.09 | 40.14 | 51.23 | 44.69 | -2.16 | 3,434 |
| 20261222/08 | 23 | 19 | 13.03 | 11.32 | 24.35 | 15.86 | -1.59 | 3,405 |
| 20261222/09 | 22 | 18 | 8.20 | 2.09 | 10.29 | 5.16 | -1.12 | 3,476 |
| 20261222/10 | 19 | 4 | 2.44 | 3.72 | 6.17 | 4.75 | -0.06 | 3,495 |
| 20261222/10 | 25 | 45 | 11.67 | -4.31 | 7.36 | 0.67 | -1.29 | 3,651 |
| 20261222/11 | 23 | 34 | 11.22 | -5.10 | 6.12 | 0.29 | -0.94 | 3,514 |
| 20261222/12 | 30 | 27 | 15.23 | -64.06 | -48.83 | -56.64 | -4.16 | 3,728 |
| 20261222/13 | 28 | 43 | 15.73 | -10.16 | 5.57 | -2.77 | -1.23 | 3,721 |
| 20261222/14 | 32 | 33 | 13.44 | 33.92 | 47.36 | 40.08 | -0.55 | 3,520 |
| 20261222/15 | 26 | 11 | 9.08 | -11.42 | -2.35 | -7.07 | +1.73 | 3,517 |
| 20261222/15 | 31 | 9 | 6.31 | 3.73 | 10.04 | 6.38 | -3.96 | 3,580 |
| 20261222/16 | 35 | 36 | 17.68 | 17.66 | 35.34 | 25.24 | -1.35 | 3,547 |
| 20261222/17 | 36 | 27 | 19.69 | -27.63 | -7.94 | -18.01 | -1.12 | 3,464 |
| 20261222/18 | 37 | 29 | 17.11 | -38.53 | -21.43 | -31.30 | -4.13 | 3,519 |
| 20261222/19 | 35 | 46 | 16.83 | -62.70 | -45.87 | -55.15 | -3.68 | 3,486 |
| 20261222/20 | 34 | 14 | 15.85 | 1.82 | 17.68 | 8.60 | +0.21 | 3,404 |
| 20261222/20 | 34 | 1 | 0.33 | -11.13 | -10.80 | -10.97 | +1.25 | 3,391 |
| 20261222/21 | 38 | 47 | 17.95 | -41.34 | -23.39 | -33.07 | -1.79 | 3,690 |
| 20261222/22 | 33 | 37 | 16.99 | -19.25 | -2.26 | -11.59 | -1.26 | 3,815 |
| 20261222/23 | 35 | 35 | 17.45 | -19.00 | -1.55 | -10.81 | -1.17 | 3,736 |
| 20261223/00 | 42 | 17 | 15.57 | -7.85 | 7.72 | -0.96 | -0.89 | 3,653 |
| 20261223/01 | 27 | 14 | 9.37 | -21.11 | -11.74 | -17.43 | -1.16 | 3,636 |
| 20261223/02 | 32 | 8 | 5.57 | -3.69 | 1.88 | -1.36 | -1.53 | 3,694 |
| 20261223/03 | 28 | 0 | 3.63 | -23.36 | -19.73 | -21.79 | +nan | 3,671 |
| 20261223/04 | 32 | 16 | 11.55 | 30.57 | 42.13 | 35.27 | -0.30 | 3,789 |
| 20261223/05 | 23 | 24 | 13.86 | -39.27 | -25.41 | -33.59 | -0.52 | 3,887 |
| 20261223/06 | 25 | 37 | 17.91 | -60.58 | -42.67 | -51.78 | -2.25 | 3,921 |
| 20261223/07 | 30 | 36 | 11.35 | -4.61 | 6.75 | 0.15 | -0.23 | 3,798 |
| 20261223/08 | 33 | 19 | 11.90 | 58.63 | 70.54 | 63.73 | -1.27 | 3,870 |
| 20261223/09 | 27 | 1 | 1.65 | -3.40 | -1.75 | -2.69 | -0.40 | 3,907 |
| 20261223/09 | 30 | 9 | 8.97 | 15.22 | 24.19 | 18.98 | -0.18 | 3,883 |
| 20261223/10 | 30 | 14 | 10.33 | -29.98 | -19.65 | -25.56 | -16.60 | 3,837 |
| 20261223/11 | 35 | 29 | 12.36 | -26.53 | -14.17 | -21.14 | -1.34 | 3,907 |
| 20261223/12 | 29 | 22 | 12.34 | 3.20 | 15.53 | 8.47 | -1.97 | 3,890 |
| 20261223/13 | 37 | 21 | 11.57 | -15.03 | -3.46 | -9.79 | -12.29 | 3,963 |
| 20261223/14 | 33 | 19 | 7.40 | -43.33 | -35.94 | -40.28 | +0.45 | 4,051 |
| 20261223/14 | 36 | 20 | 6.04 | 18.47 | 24.51 | 21.16 | +0.34 | 3,831 |
| 20261223/15 | 37 | 34 | 11.47 | -48.63 | -37.17 | -43.45 | -3.86 | 3,780 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.47 | -100.23 | -84.76 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.77 | -69.58 | -67.81 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.26 | -78.28 | -56.02 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.16 | -72.04 | -55.88 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 25.72 | -77.14 | -51.42 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 12.48 | -50.52 | -38.04 |
| Will the highest temperature in London be 10°C on December 21? | 2.19 | 43.76 | 45.95 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.71 | 20.12 | 50.83 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in London be 9°C on December 21? | 7.77 | 59.35 | 67.13 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.16 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.41 | 107.39 | 111.80 |