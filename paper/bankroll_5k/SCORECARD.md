# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/17.

## Since start
- **Hours replayed:** 148 (128.0 h of data).
- **Reward:** $2,327.11 (pessimistic $1,102.92, optimistic $2,996.64).
- **Fill PnL** (marked to mid): $-1,372.20 on 3,340 fills, $60,559 traded.
- **Net:** $954.91, pessimistic $-269.28. That is about $179 per day (pessimistic $-50).
- **Hours with a positive net:** 89 of 148.

- **Open inventory now:** $4,871.37 across 128 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $603.48, pessimistic $-620.71. Inventory at liquidation $4,519.94 against $4,871.37 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.10% (pessimistic -5.39%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $208.55 (pessimistic $99.36, optimistic $290.74).
- **Fill PnL** (marked to mid): $-265.50 on 291 fills, $7,084 traded.
- **Net:** $-56.95, pessimistic $-166.13. That is about $-68 per day (pessimistic $-200).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/10 | 20 | 22 | 11.51 | -124.81 | -113.30 | -117.66 | -0.64 | 5,169 |
| 20261221/11 | 17 | 11 | 5.35 | -14.64 | -9.29 | -12.43 | +0.21 | 5,078 |
| 20261221/12 | 18 | 6 | 8.21 | -0.22 | 7.99 | 4.47 | +0.58 | 5,034 |
| 20261221/13 | 18 | 9 | 5.48 | 57.67 | 63.14 | 59.97 | -2.62 | 4,893 |
| 20261221/14 | 22 | 13 | 7.64 | 1.20 | 8.84 | 4.36 | -1.43 | 4,927 |
| 20261221/15 | 19 | 4 | 6.13 | 9.45 | 15.58 | 11.98 | +0.55 | 4,869 |
| 20261221/15 | 19 | 3 | 5.21 | -273.23 | -268.02 | -269.57 | +0.47 | 4,571 |
| 20261221/16 | 20 | 4 | 4.81 | 4.38 | 9.19 | 5.93 | +0.25 | 4,544 |
| 20261221/17 | 19 | 8 | 3.16 | 80.67 | 83.82 | 81.68 | +2.15 | 4,539 |
| 20261221/18 | 18 | 7 | 4.10 | 3.03 | 7.14 | 5.12 | -2.19 | 4,677 |
| 20261221/19 | 17 | 28 | 4.81 | 56.84 | 61.64 | 59.17 | +0.27 | 4,845 |
| 20261221/20 | 17 | 5 | 6.86 | 1.80 | 8.66 | 5.95 | -3.83 | 4,866 |
| 20261221/23 | 16 | 3 | 5.70 | 7.68 | 13.38 | 9.57 | -1.58 | 4,830 |
| 20261222/00 | 14 | 6 | 5.33 | -10.75 | -5.42 | -8.94 | -0.43 | 4,851 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening weekend in 2026? | 69.05 | -187.99 | -118.93 |
| Will MrBeast's next video get between 60 and 70 million views on week 1? | 51.51 | -161.57 | -110.06 |
| Will Avengers: Doomsday have the best domestic opening weekend in 2026? | 54.86 | -161.98 | -107.12 |
| Will "Avengers: Doomsday" score at least 40 on the Rotten Tomatoes Tomatometer? | 32.35 | -132.98 | -100.63 |
| Will the highest temperature in Tel Aviv be 21°C on December 21? | 2.96 | -102.65 | -99.70 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 24.93 | -88.04 | -63.11 |
| Will "Zero A.D." gross at least $4M on its 2nd weekend? | 17.48 | -75.61 | -58.13 |
| Will the highest temperature in Paris be 11°C on December 18? | 1.58 | -54.57 | -52.99 |
| Will "Dr. Seuss' The Grinch" be the top US Netflix movie this week? | 15.83 | 63.78 | 79.60 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 91.91 | -7.78 | 84.13 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 4.93 | 90.87 | 95.80 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 340m and 360m? | 173.61 | -74.74 | 98.87 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 21.18 | 94.59 | 115.77 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 112.18 | 71.18 | 183.36 |
| Will Spider-Man die in Avengers: Doomsday? | 100.12 | 86.81 | 186.94 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 239.23 | -11.30 | 227.94 |