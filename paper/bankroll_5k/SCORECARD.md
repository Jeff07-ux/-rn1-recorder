# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 90 (78.0 h of data).
- **Reward:** $1,921.84 (pessimistic $916.34, optimistic $2,455.11).
- **Fill PnL** (marked to mid): $-886.21 on 2,661 fills, $46,322 traded.
- **Net:** $1,035.62, pessimistic $30.13. That is about $319 per day (pessimistic $9).
- **Hours with a positive net:** 58 of 90.

- **Open inventory now:** $4,571.63 across 117 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $730.00, pessimistic $-275.49. Inventory at liquidation $4,266.01 against $4,571.63 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +20.71% (pessimistic +0.60%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $372.04 (pessimistic $167.04, optimistic $450.64).
- **Fill PnL** (marked to mid): $-542.23 on 494 fills, $8,461 traded.
- **Net:** $-170.18, pessimistic $-375.19. That is about $-201 per day (pessimistic $-444).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/05 | 42 | 24 | 22.64 | 19.80 | 42.44 | 31.09 | -0.94 | 3,300 |
| 20261219/06 | 36 | 31 | 22.75 | 12.72 | 35.46 | 22.62 | -1.29 | 3,388 |
| 20261219/07 | 41 | 32 | 26.50 | -87.81 | -61.31 | -76.08 | -2.79 | 3,463 |
| 20261219/08 | 40 | 43 | 27.00 | 23.96 | 50.96 | 36.22 | +0.18 | 3,754 |
| 20261219/09 | 37 | 26 | 22.03 | -107.55 | -85.52 | -98.39 | -11.75 | 3,920 |
| 20261219/10 | 34 | 6 | 15.46 | 37.69 | 53.15 | 43.34 | +0.30 | 3,932 |
| 20261219/10 | 31 | 3 | 5.36 | 9.30 | 14.66 | 11.48 | -0.41 | 3,888 |
| 20261219/11 | 38 | 21 | 24.97 | -1.59 | 23.38 | 9.69 | -0.05 | 4,035 |
| 20261219/12 | 37 | 9 | 28.18 | -44.56 | -16.38 | -31.92 | -4.87 | 4,016 |
| 20261219/13 | 36 | 39 | 23.96 | 2.38 | 26.35 | 14.09 | -2.70 | 4,034 |
| 20261219/14 | 36 | 29 | 20.20 | 116.58 | 136.78 | 126.17 | -1.02 | 4,415 |
| 20261219/15 | 33 | 9 | 20.25 | -13.11 | 7.14 | -3.99 | +1.97 | 4,467 |
| 20261219/16 | 28 | 0 | 2.15 | -2.69 | -0.54 | -1.80 | +nan | 4,465 |
| 20261219/16 | 31 | 36 | 13.61 | 16.86 | 30.47 | 23.74 | -0.10 | 4,254 |
| 20261219/17 | 31 | 14 | 16.38 | 24.20 | 40.58 | 31.81 | -0.66 | 4,337 |
| 20261219/18 | 26 | 20 | 16.30 | 14.59 | 30.90 | 22.27 | +0.40 | 4,253 |
| 20261219/19 | 23 | 29 | 16.84 | 73.49 | 90.33 | 80.16 | -4.49 | 4,118 |
| 20261219/20 | 27 | 16 | 19.44 | -9.33 | 10.10 | -1.14 | -0.55 | 4,237 |
| 20261219/21 | 23 | 11 | 9.80 | -109.89 | -100.09 | -105.55 | -1.92 | 4,141 |
| 20261219/21 | 25 | 17 | 10.90 | 48.72 | 59.62 | 53.46 | +0.53 | 4,418 |
| 20261219/22 | 26 | 18 | 14.27 | -17.88 | -3.61 | -11.89 | +0.49 | 4,360 |
| 20261219/23 | 28 | 24 | 23.37 | 73.10 | 96.47 | 85.46 | -1.56 | 4,066 |
| 20261220/00 | 25 | 10 | 10.88 | 44.84 | 55.72 | 49.52 | -1.47 | 4,045 |
| 20261220/01 | 27 | 17 | 20.33 | 1.53 | 21.86 | 11.01 | +0.65 | 4,144 |
| 20261220/02 | 26 | 28 | 16.52 | -251.53 | -235.02 | -243.93 | -3.46 | 3,903 |
| 20261220/02 | 20 | 2 | 0.10 | -6.20 | -6.10 | -6.16 | +1.75 | 3,954 |
| 20261220/03 | 31 | 26 | 18.39 | -30.48 | -12.09 | -21.82 | -1.31 | 4,129 |
| 20261220/04 | 27 | 32 | 23.11 | 7.09 | 30.20 | 19.73 | -2.66 | 4,273 |
| 20261220/05 | 32 | 37 | 18.98 | 7.55 | 26.53 | 16.07 | -1.33 | 4,204 |
| 20261220/06 | 32 | 45 | 17.79 | -11.69 | 6.10 | -4.46 | -1.35 | 4,339 |
| 20261220/07 | 29 | 9 | 21.24 | 1.00 | 22.24 | 11.42 | -2.44 | 4,292 |
| 20261220/08 | 28 | 17 | 10.78 | -21.75 | -10.97 | -16.20 | -2.77 | 4,337 |
| 20261220/08 | 27 | 5 | 9.11 | 16.50 | 25.61 | 20.42 | -3.39 | 4,390 |
| 20261220/09 | 31 | 12 | 19.54 | -56.32 | -36.78 | -47.73 | -0.78 | 4,250 |
| 20261220/10 | 30 | 17 | 24.60 | 32.82 | 57.42 | 44.69 | -3.17 | 4,288 |
| 20261220/11 | 32 | 29 | 26.12 | -131.16 | -105.04 | -119.82 | -8.49 | 4,437 |
| 20261220/12 | 28 | 25 | 17.09 | 19.47 | 36.56 | 27.13 | -3.15 | 4,318 |
| 20261220/13 | 30 | 21 | 12.75 | -5.59 | 7.17 | 0.01 | -1.82 | 4,351 |
| 20261220/17 | 26 | 8 | 4.00 | 28.61 | 32.61 | 30.00 | -0.53 | 4,413 |
| 20261220/18 | 25 | 21 | 24.00 | 22.70 | 46.71 | 33.60 | -0.43 | 4,458 |
| 20261220/19 | 24 | 11 | 14.57 | 66.91 | 81.48 | 73.19 | +0.32 | 4,467 |
| 20261220/20 | 29 | 11 | 17.75 | -83.53 | -65.78 | -76.84 | -0.17 | 4,431 |
| 20261220/21 | 29 | 16 | 17.57 | 8.28 | 25.85 | 13.92 | +0.47 | 4,387 |
| 20261220/22 | 29 | 42 | 17.97 | -21.67 | -3.70 | -14.41 | -0.75 | 4,352 |
| 20261220/23 | 22 | 5 | 3.00 | -17.64 | -14.63 | -16.21 | -4.57 | 4,309 |
| 20261220/23 | 25 | 17 | 16.15 | -18.97 | -2.82 | -10.57 | -2.86 | 4,446 |
| 20261221/00 | 22 | 30 | 12.77 | -58.44 | -45.68 | -53.01 | -0.38 | 4,547 |
| 20261221/01 | 22 | 28 | 8.11 | -38.18 | -30.07 | -34.20 | +0.64 | 4,572 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 68.75 | -189.08 | -120.32 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 53.11 | -165.95 | -112.85 |
| Will "Avengers: Doomsday" score at least 40 on the Rotten Tomatoes Tomatometer? | 32.35 | -132.98 | -100.63 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 42.19 | -133.71 | -91.51 |
| Will "Zero A.D." gross at least $4M on its 2nd weekend? | 17.48 | -75.61 | -58.13 |
| Will the highest temperature in Paris be 11°C on December 18? | 1.58 | -54.57 | -52.99 |
| Will the highest temperature in Tel Aviv be 20°C on December 20? | 4.20 | -52.94 | -48.74 |
| Will the highest temperature in New York City be between 48-49°F on December 18? | 0.85 | -42.62 | -41.77 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 20.69 | 55.79 | 76.48 |
| Will "Dr. Seuss' The Grinch" be the top US Netflix movie this week? | 15.83 | 63.78 | 79.60 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 173.61 | -73.90 | 99.71 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 95.88 | 33.31 | 129.18 |
| Will Spider-Man die in Avengers: Doomsday? | 95.15 | 46.35 | 141.50 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 226.43 | -19.08 | 207.35 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 98.98 | 129.91 | 228.89 |