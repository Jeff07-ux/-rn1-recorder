# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 76 (65.8 h of data).
- **Reward:** $1,705.36 (pessimistic $822.48, optimistic $2,200.80).
- **Fill PnL** (marked to mid): $-689.83 on 2,380 fills, $41,165 traded.
- **Net:** $1,015.54, pessimistic $132.65. That is about $370 per day (pessimistic $48).
- **Hours with a positive net:** 51 of 76.

- **Open inventory now:** $4,249.98 across 109 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $776.66, pessimistic $-106.23. Inventory at liquidation $4,011.10 against $4,249.98 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +20.31% (pessimistic +2.65%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 31 markets with about $3,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $370.30 (pessimistic $171.39, optimistic $470.29).
- **Fill PnL** (marked to mid): $-84.83 on 463 fills, $7,830 traded.
- **Net:** $285.47, pessimistic $86.56. That is about $338 per day (pessimistic $103).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261220/04 | 27 | 32 | 23.11 | 7.09 | 30.20 | 19.73 | -2.66 | 4,273 |
| 20261220/05 | 32 | 37 | 18.98 | 7.55 | 26.53 | 16.07 | -1.33 | 4,204 |
| 20261220/06 | 32 | 45 | 17.79 | -11.69 | 6.10 | -4.46 | -1.35 | 4,339 |
| 20261220/07 | 29 | 9 | 21.24 | 1.00 | 22.24 | 11.42 | -2.44 | 4,292 |
| 20261220/08 | 28 | 17 | 10.78 | -21.75 | -10.97 | -16.20 | -2.77 | 4,337 |
| 20261220/08 | 27 | 5 | 9.11 | 16.50 | 25.61 | 20.42 | -3.39 | 4,390 |
| 20261220/09 | 31 | 12 | 19.54 | -56.32 | -36.78 | -47.73 | -0.78 | 4,250 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 62.28 | -189.87 | -127.59 |
| Will "Avengers: Doomsday" score at least 40 on the Rotten Tomatoes Tomatometer? | 32.35 | -132.98 | -100.63 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 51.69 | -152.04 | -100.35 |
| Will "Zero A.D." gross at least $4M on its 2nd weekend? | 17.48 | -75.61 | -58.13 |
| Will the highest temperature in Paris be 11°C on December 18? | 1.58 | -54.57 | -52.99 |
| Will the highest temperature in New York City be between 48-49°F on December 18? | 0.85 | -42.62 | -41.77 |
| Will JD Vance say "Family" 10+ times during his AmericaFest 2026 speech? | 12.78 | -45.24 | -32.46 |
| Will the average Ornn B200 rental price in December 2026 be above $8.60? | 14.09 | -43.09 | -29.00 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 42.95 | 31.50 | 74.45 |
| Will "Dr. Seuss' The Grinch" be the top US Netflix movie this week? | 14.17 | 61.38 | 75.54 |
| Will Professor X die in Avengers: Doomsday? | 13.62 | 72.65 | 86.27 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 70.32 | 25.07 | 95.40 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 161.96 | -45.66 | 116.30 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 77.46 | 107.12 | 184.58 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 193.87 | -2.82 | 191.05 |