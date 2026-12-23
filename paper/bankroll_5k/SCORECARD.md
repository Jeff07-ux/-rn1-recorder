# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 162 (140.1 h of data).
- **Reward:** $2,408.63 (pessimistic $1,141.31, optimistic $3,106.28).
- **Fill PnL** (marked to mid): $-1,384.06 on 3,437 fills, $62,919 traded.
- **Net:** $1,024.57, pessimistic $-242.76. That is about $175 per day (pessimistic $-42).
- **Hours with a positive net:** 94 of 162.

- **Open inventory now:** $5,130.80 across 128 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $737.10, pessimistic $-530.23. Inventory at liquidation $4,843.33 against $5,130.80 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +20.49% (pessimistic -4.86%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $190.87 (pessimistic $92.49, optimistic $257.10).
- **Fill PnL** (marked to mid): $-216.28 on 249 fills, $6,207 traded.
- **Net:** $-25.40, pessimistic $-123.79. That is about $-29 per day (pessimistic $-142).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/01 | 14 | 5 | 6.26 | -9.35 | -3.09 | -6.53 | -1.34 | 4,910 |
| 20261222/02 | 13 | 3 | 2.04 | -1.54 | 0.50 | -0.75 | +0.09 | 4,926 |
| 20261222/03 | 12 | 2 | 8.39 | -22.12 | -13.73 | -20.56 | +0.79 | 4,915 |
| 20261222/04 | 14 | 2 | 1.08 | 13.74 | 14.82 | 14.16 | -2.75 | 4,971 |
| 20261222/04 | 14 | 2 | 0.62 | 25.80 | 26.42 | 26.05 | -0.50 | 4,952 |
| 20261222/05 | 16 | 7 | 3.39 | 6.30 | 9.69 | 7.73 | -3.95 | 4,911 |
| 20261222/06 | 15 | 3 | 3.97 | -23.75 | -19.78 | -21.92 | -1.62 | 4,834 |
| 20261222/07 | 16 | 4 | 4.23 | 3.92 | 8.14 | 5.41 | +0.38 | 4,766 |
| 20261222/08 | 19 | 3 | 7.57 | -24.31 | -16.74 | -21.96 | +0.64 | 4,712 |
| 20261222/09 | 17 | 8 | 3.89 | -5.20 | -1.31 | -3.89 | -0.03 | 4,739 |
| 20261222/10 | 16 | 9 | 1.03 | -4.21 | -3.18 | -3.83 | +0.51 | 4,856 |
| 20261222/10 | 16 | 9 | 5.25 | 1.51 | 6.76 | 3.53 | +0.12 | 4,931 |
| 20261222/11 | 18 | 11 | 5.97 | 0.49 | 6.46 | 2.88 | -1.05 | 4,650 |
| 20261222/12 | 18 | 10 | 9.17 | -52.38 | -43.21 | -48.62 | -1.90 | 5,083 |
| 20261222/13 | 17 | 25 | 8.10 | -25.78 | -17.69 | -21.71 | -3.79 | 5,150 |
| 20261222/14 | 18 | 14 | 8.64 | 16.83 | 25.48 | 20.79 | +0.67 | 4,965 |
| 20261222/15 | 17 | 1 | 5.84 | 10.18 | 16.02 | 12.83 | +0.60 | 4,814 |
| 20261222/15 | 20 | 7 | 3.99 | -10.32 | -6.34 | -8.75 | -3.82 | 4,843 |
| 20261222/16 | 20 | 9 | 13.96 | 62.99 | 76.95 | 69.31 | -3.86 | 4,860 |
| 20261222/17 | 18 | 18 | 12.03 | -17.39 | -5.36 | -11.70 | -0.88 | 4,743 |
| 20261222/18 | 16 | 5 | 9.26 | -6.37 | 2.89 | -1.80 | -0.75 | 4,633 |
| 20261222/19 | 18 | 8 | 6.52 | -13.59 | -7.07 | -10.71 | -2.08 | 4,529 |
| 20261222/20 | 20 | 12 | 9.29 | -19.43 | -10.15 | -14.54 | +0.77 | 4,550 |
| 20261222/20 | 20 | 1 | 0.16 | -3.60 | -3.43 | -3.52 | +1.25 | 4,545 |
| 20261222/21 | 19 | 26 | 11.46 | -50.65 | -39.19 | -45.00 | -2.63 | 4,577 |
| 20261222/22 | 22 | 26 | 12.60 | -14.70 | -2.10 | -8.81 | -1.21 | 4,614 |
| 20261222/23 | 22 | 20 | 19.92 | -10.51 | 9.41 | 0.45 | -2.38 | 4,623 |
| 20261223/00 | 21 | 3 | 12.86 | 1.57 | 14.43 | 7.64 | -0.46 | 4,797 |
| 20261223/01 | 15 | 5 | 8.02 | -3.79 | 4.23 | -0.09 | -0.79 | 4,629 |
| 20261223/02 | 16 | 5 | 5.82 | -2.22 | 3.60 | 0.60 | -1.98 | 4,585 |
| 20261223/03 | 16 | 0 | 2.27 | -41.88 | -39.62 | -40.79 | +nan | 4,543 |
| 20261223/04 | 20 | 13 | 10.05 | -22.54 | -12.49 | -18.33 | -2.31 | 4,814 |
| 20261223/05 | 19 | 24 | 9.82 | -1.86 | 7.97 | 2.48 | -1.78 | 4,703 |
| 20261223/06 | 19 | 30 | 16.53 | -57.83 | -41.30 | -48.46 | -2.26 | 4,871 |
| 20261223/07 | 16 | 12 | 9.41 | 3.20 | 12.61 | 7.15 | +0.69 | 4,810 |
| 20261223/08 | 17 | 8 | 7.72 | 60.04 | 67.76 | 63.17 | -0.48 | 4,903 |
| 20261223/09 | 14 | 0 | 1.07 | 4.94 | 6.01 | 5.37 | +nan | 4,908 |
| 20261223/09 | 18 | 7 | 6.80 | 11.75 | 18.55 | 14.68 | +0.01 | 4,867 |
| 20261223/10 | 17 | 5 | 4.57 | -46.39 | -41.82 | -44.63 | -5.31 | 5,024 |
| 20261223/11 | 14 | 5 | 4.79 | -35.87 | -31.08 | -33.97 | -1.51 | 5,051 |
| 20261223/12 | 14 | 0 | 4.44 | -6.15 | -1.72 | -4.38 | +nan | 5,045 |
| 20261223/13 | 16 | 8 | 3.75 | -35.94 | -32.20 | -34.50 | -11.45 | 4,986 |
| 20261223/14 | 15 | 0 | 4.49 | -12.38 | -7.89 | -10.14 | +nan | 4,974 |
| 20261223/14 | 15 | 5 | 3.18 | -36.89 | -33.70 | -35.38 | -0.21 | 4,826 |
| 20261223/15 | 17 | 19 | 7.41 | -36.73 | -29.32 | -33.09 | -0.56 | 4,905 |
| 20261223/16 | 14 | 15 | 6.26 | -20.33 | -14.06 | -16.38 | -4.20 | 4,728 |
| 20261223/17 | 16 | 7 | 8.01 | 159.62 | 167.63 | 164.27 | -2.71 | 4,966 |
| 20261223/18 | 16 | 6 | 9.63 | -20.73 | -11.10 | -15.64 | -0.54 | 5,131 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 69.05 | -187.99 | -118.93 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 51.51 | -161.57 | -110.06 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 25.92 | -135.78 | -109.86 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 54.86 | -161.98 | -107.12 |
| Will "Avengers: Doomsday" score at least 40 on the Rotten Tomatoes Tomatometer? | 32.35 | -132.98 | -100.63 |
| Will the highest temperature in Tel Aviv be 21°C on December 21? | 2.96 | -102.65 | -99.70 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 24.93 | -89.50 | -64.57 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 55.98 | -117.92 | -61.93 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 92.16 | 0.94 | 93.11 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 173.61 | -74.74 | 98.87 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 21.34 | 92.49 | 113.83 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 6.00 | 123.29 | 129.30 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 112.18 | 71.18 | 183.36 |
| Will Spider-Man die in Avengers: Doomsday? | 100.12 | 86.81 | 186.94 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 239.23 | -11.30 | 227.94 |