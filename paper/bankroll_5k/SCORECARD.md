# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 69 (59.7 h of data).
- **Reward:** $1,584.81 (pessimistic $765.62, optimistic $2,050.01).
- **Fill PnL** (marked to mid): $-632.21 on 2,223 fills, $38,999 traded.
- **Net:** $952.60, pessimistic $133.41. That is about $383 per day (pessimistic $54).
- **Hours with a positive net:** 46 of 69.

- **Open inventory now:** $4,128.57 across 106 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $557.11, pessimistic $-262.08. Inventory at liquidation $3,733.08 against $4,128.57 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.05% (pessimistic +2.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 31 markets with about $3,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $396.72 (pessimistic $179.41, optimistic $507.96).
- **Fill PnL** (marked to mid): $-107.58 on 453 fills, $8,267 traded.
- **Net:** $289.14, pessimistic $71.84. That is about $343 per day (pessimistic $85).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261218/20 | 37 | 58 | 25.51 | 5.65 | 31.16 | 17.85 | -1.85 | 2,909 |
| 20261218/21 | 37 | 53 | 26.93 | -139.41 | -112.48 | -125.98 | -1.41 | 3,048 |
| 20261218/22 | 31 | 29 | 27.15 | 3.49 | 30.63 | 18.66 | +0.30 | 2,901 |
| 20261218/23 | 38 | 60 | 27.82 | -11.06 | 16.76 | 2.15 | -0.89 | 2,947 |
| 20261218/23 | 35 | 12 | 3.25 | -49.95 | -46.70 | -48.12 | -4.59 | 3,129 |
| 20261219/00 | 37 | 13 | 28.24 | -27.87 | 0.37 | -13.84 | +0.00 | 3,114 |
| 20261219/01 | 35 | 13 | 32.39 | 10.94 | 43.32 | 26.69 | -2.47 | 3,191 |
| 20261219/02 | 36 | 29 | 28.13 | 62.99 | 91.12 | 77.18 | +1.34 | 3,256 |
| 20261219/03 | 39 | 23 | 27.71 | -60.88 | -33.17 | -45.70 | -0.34 | 3,250 |
| 20261219/04 | 36 | 17 | 21.30 | -42.52 | -21.21 | -31.51 | -1.80 | 3,271 |
| 20261219/05 | 33 | 7 | 6.93 | 29.26 | 36.20 | 32.18 | -0.57 | 3,286 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 57.94 | -182.98 | -125.04 |
| Will "Avengers: Doomsday" score at least 40 on the Rotten Tomatoes Tomatometer? | 30.25 | -122.07 | -91.81 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 50.73 | -117.45 | -66.73 |
| Will "Zero A.D." gross at least $4M on its 2nd weekend? | 17.48 | -75.61 | -58.13 |
| Will the highest temperature in Paris be 11°C on December 18? | 1.58 | -54.57 | -52.99 |
| Will the highest temperature in New York City be between 48-49°F on December 18? | 0.85 | -42.62 | -41.77 |
| Will JD Vance say "Family" 10+ times during his AmericaFest 2026 speech? | 12.78 | -45.24 | -32.46 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 24.31 | -54.17 | -29.86 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 22.32 | 45.63 | 67.95 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 42.38 | 31.73 | 74.11 |
| Will "Dr. Seuss' The Grinch" be the top US Netflix movie this week? | 14.17 | 61.38 | 75.54 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 53.33 | 31.29 | 84.63 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 152.48 | -24.46 | 128.01 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 174.83 | -9.32 | 165.51 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 59.92 | 111.21 | 171.13 |