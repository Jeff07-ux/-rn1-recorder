# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 31 (27.3 h of data).
- **Reward:** $860.84 (pessimistic $424.32, optimistic $1,120.02).
- **Fill PnL** (marked to mid): $-249.97 on 1,369 fills, $23,934 traded.
- **Net:** $610.88, pessimistic $174.35. That is about $537 per day (pessimistic $153).
- **Hours with a positive net:** 21 of 31.

- **Open inventory now:** $2,644.76 across 74 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +12.22% (pessimistic +3.49%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 35 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $633.68 (pessimistic $314.84, optimistic $815.41).
- **Fill PnL** (marked to mid): $-108.89 on 1,042 fills, $17,782 traded.
- **Net:** $524.79, pessimistic $205.96. That is about $594 per day (pessimistic $233).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261217/17 | 33 | 72 | 42.07 | -34.34 | 7.73 | -10.83 | -0.65 | 741 |
| 20261217/18 | 32 | 94 | 43.91 | -60.57 | -16.66 | -38.77 | -1.76 | 1,024 |
| 20261217/19 | 30 | 29 | 31.62 | 9.75 | 41.37 | 23.94 | -1.58 | 1,116 |
| 20261217/20 | 37 | 23 | 32.05 | 16.99 | 49.04 | 31.78 | -0.36 | 959 |
| 20261217/20 | 37 | 7 | 7.79 | 0.48 | 8.27 | 4.00 | -2.49 | 975 |
| 20261217/21 | 44 | 52 | 44.03 | -38.14 | 5.89 | -18.24 | -3.16 | 1,822 |
| 20261217/22 | 30 | 50 | 25.70 | -35.25 | -9.55 | -23.47 | -2.54 | 1,940 |
| 20261217/23 | 35 | 23 | 24.51 | 19.69 | 44.20 | 30.86 | -1.86 | 1,931 |
| 20261218/00 | 30 | 31 | 24.77 | -5.93 | 18.84 | 4.74 | -0.55 | 2,313 |
| 20261218/01 | 35 | 22 | 24.95 | 5.79 | 30.75 | 17.72 | -1.85 | 2,266 |
| 20261218/02 | 30 | 5 | 6.51 | -21.86 | -15.35 | -18.84 | -3.27 | 2,118 |
| 20261218/02 | 42 | 24 | 26.44 | -13.14 | 13.30 | -0.47 | -1.51 | 2,058 |
| 20261218/03 | 36 | 49 | 51.52 | -22.82 | 28.69 | 9.36 | -0.53 | 2,266 |
| 20261218/04 | 35 | 80 | 35.41 | -83.53 | -48.12 | -65.37 | -2.40 | 2,445 |
| 20261218/05 | 40 | 36 | 32.80 | 53.27 | 86.07 | 67.63 | -0.21 | 2,486 |
| 20261218/06 | 34 | 56 | 35.17 | -107.38 | -72.22 | -90.48 | -2.40 | 2,388 |
| 20261218/07 | 36 | 34 | 21.10 | 70.96 | 92.07 | 81.35 | -2.10 | 2,617 |
| 20261218/07 | 35 | 32 | 10.26 | -37.05 | -26.80 | -32.45 | -1.42 | 2,650 |
| 20261218/08 | 31 | 32 | 30.71 | -66.19 | -35.48 | -52.15 | -2.50 | 2,546 |
| 20261218/09 | 33 | 44 | 32.16 | 102.75 | 134.91 | 118.58 | -3.75 | 2,710 |
| 20261218/10 | 34 | 62 | 29.37 | 10.95 | 40.31 | 25.69 | -1.44 | 3,120 |
| 20261218/11 | 35 | 32 | 36.49 | -0.18 | 36.31 | 19.89 | -1.93 | 3,124 |
| 20261218/12 | 38 | 43 | 28.20 | -18.53 | 9.67 | -4.54 | -0.84 | 3,514 |
| 20261218/13 | 34 | 40 | 24.09 | -16.23 | 7.86 | -6.35 | -0.38 | 3,364 |
| 20261218/14 | 33 | 47 | 21.86 | -47.44 | -25.57 | -36.61 | -3.79 | 3,261 |
| 20261218/15 | 35 | 66 | 22.92 | 151.61 | 174.53 | 164.28 | -1.48 | 2,916 |
| 20261218/16 | 39 | 92 | 21.33 | -17.46 | 3.86 | -8.46 | -1.35 | 3,139 |
| 20261218/17 | 35 | 66 | 32.34 | 49.04 | 81.37 | 66.70 | -1.15 | 3,070 |
| 20261218/18 | 35 | 41 | 17.27 | -75.77 | -58.50 | -67.91 | -1.02 | 3,121 |
| 20261218/18 | 36 | 50 | 15.17 | 0.02 | 15.19 | 7.37 | -1.05 | 2,715 |
| 20261218/19 | 35 | 35 | 28.35 | -39.45 | -11.11 | -24.58 | +0.13 | 2,645 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Paris be 11°C on December 18? | 1.58 | -54.57 | -52.99 |
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 33.11 | -79.34 | -46.22 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 19.19 | -63.90 | -44.71 |
| Will the highest temperature in New York City be between 48-49°F on December 18? | 0.85 | -42.62 | -41.77 |
| Will "Avengers: Doomsday" score at least 43 on the Rotten Tomatoes Tomatometer? | 9.64 | -33.23 | -23.59 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 2.67 | -23.77 | -21.11 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 4.31 | -23.15 | -18.84 |
| Will the highest temperature in Helsinki be 1°C on December 18? | 0.00 | -18.73 | -18.73 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 7.27 | 35.79 | 43.05 |
| Will the highest temperature in Miami be between 74-75°F on December 18? | 2.72 | 43.76 | 46.48 |
| Will Loki die in Avengers: Doomsday? | 50.98 | 0.87 | 51.85 |
| Will Spider-Man die in Avengers: Doomsday? | 41.42 | 25.57 | 66.99 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 28.59 | 51.05 | 79.64 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 89.38 | 9.39 | 98.77 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 71.56 | 49.72 | 121.28 |