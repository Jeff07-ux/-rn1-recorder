# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 52 (45.5 h of data).
- **Reward:** $1,335.06 (pessimistic $651.09, optimistic $1,730.51).
- **Fill PnL** (marked to mid): $-604.99 on 1,917 fills, $33,335 traded.
- **Net:** $730.07, pessimistic $46.09. That is about $385 per day (pessimistic $24).
- **Hours with a positive net:** 35 of 52.

- **Open inventory now:** $4,034.49 across 100 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +14.60% (pessimistic +0.92%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $4,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $535.00 (pessimistic $256.84, optimistic $695.22).
- **Fill PnL** (marked to mid): $-470.23 on 674 fills, $11,521 traded.
- **Net:** $64.77, pessimistic $-213.38. That is about $76 per day (pessimistic $-252).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 53.44 | -157.65 | -104.21 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 23.94 | -83.33 | -59.38 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 44.59 | -100.57 | -55.98 |
| Will the highest temperature in Paris be 11°C on December 18? | 1.58 | -54.57 | -52.99 |
| Will the highest temperature in New York City be between 48-49°F on December 18? | 0.85 | -42.62 | -41.77 |
| Will "Zero A.D." gross at least $4M on its 2nd weekend? | 6.62 | -31.77 | -25.15 |
| Will "Avengers: Doomsday" score at least 43 on the Rotten Tomatoes Tomatometer? | 9.64 | -33.23 | -23.59 |
| Howard Lutnick out as Secretary of Commerce by January 31, 2027? | 8.52 | -31.98 | -23.45 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? | 7.86 | 39.19 | 47.05 |
| Will Loki die in Avengers: Doomsday? | 50.98 | 0.87 | 51.85 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 38.37 | 29.88 | 68.25 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 40.51 | 28.79 | 69.30 |
| Will Professor X die in Avengers: Doomsday? | 10.24 | 65.69 | 75.92 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 133.87 | -4.96 | 128.91 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 124.36 | 30.49 | 154.85 |