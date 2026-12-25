# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 127 (109.2 h of data).
- **Reward:** $1,375.49 (pessimistic $621.83, optimistic $1,853.61).
- **Fill PnL** (marked to mid): $-595.18 on 2,703 fills, $42,209 traded.
- **Net:** $780.31, pessimistic $26.65. That is about $172 per day (pessimistic $6).
- **Hours with a positive net:** 79 of 127.

- **Open inventory now:** $4,319.66 across 157 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $470.25, pessimistic $-283.41. Inventory at liquidation $4,009.60 against $4,319.66 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +15.61% (pessimistic +0.53%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $149.54 (pessimistic $62.82, optimistic $217.66).
- **Fill PnL** (marked to mid): $-104.77 on 294 fills, $4,663 traded.
- **Net:** $44.77, pessimistic $-41.95. That is about $52 per day (pessimistic $-48).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/20 | 36 | 13 | 9.31 | -27.98 | -18.67 | -23.98 | +0.46 | 3,933 |
| 20261223/21 | 36 | 29 | 16.73 | -1.13 | 15.60 | 6.14 | -1.19 | 3,867 |
| 20261223/22 | 40 | 21 | 12.29 | -42.25 | -29.97 | -37.02 | -0.44 | 3,816 |
| 20261223/23 | 29 | 17 | 12.40 | 33.53 | 45.93 | 39.21 | -2.09 | 3,846 |
| 20261224/00 | 29 | 15 | 14.26 | -42.09 | -27.83 | -35.26 | +0.84 | 3,806 |
| 20261224/01 | 27 | 8 | 5.86 | 6.80 | 12.66 | 9.39 | -0.30 | 3,903 |
| 20261224/01 | 31 | 11 | 7.30 | 6.78 | 14.08 | 9.82 | -3.71 | 3,803 |
| 20261224/02 | 29 | 14 | 9.28 | -35.56 | -26.28 | -31.70 | -1.18 | 4,076 |
| 20261224/03 | 32 | 1 | 8.41 | -9.13 | -0.72 | -5.67 | +1.00 | 4,050 |
| 20261224/04 | 32 | 17 | 10.18 | -9.21 | 0.97 | -4.37 | -0.81 | 4,097 |
| 20261224/05 | 31 | 27 | 10.50 | 19.36 | 29.86 | 24.01 | -1.09 | 4,129 |
| 20261224/06 | 31 | 8 | 7.78 | 10.26 | 18.04 | 13.56 | +0.77 | 4,193 |
| 20261224/10 | 26 | 0 | 0.20 | 7.03 | 7.23 | 7.10 | +nan | 4,200 |
| 20261224/11 | 32 | 10 | 8.48 | -21.34 | -12.86 | -17.59 | -3.95 | 4,091 |
| 20261224/12 | 32 | 18 | 9.27 | -17.70 | -8.43 | -13.77 | +0.24 | 4,026 |
| 20261224/13 | 30 | 15 | 6.53 | 7.46 | 13.99 | 10.12 | +0.22 | 4,125 |
| 20261224/14 | 32 | 17 | 7.48 | 12.86 | 20.35 | 16.16 | -2.55 | 4,125 |
| 20261224/15 | 33 | 16 | 8.24 | -42.29 | -34.06 | -38.86 | -3.99 | 4,135 |
| 20261224/16 | 31 | 10 | 5.30 | -18.78 | -13.48 | -16.19 | -0.53 | 4,101 |
| 20261224/16 | 33 | 14 | 5.59 | 9.58 | 15.17 | 12.08 | +0.28 | 4,138 |
| 20261224/17 | 35 | 24 | 6.74 | 19.62 | 26.36 | 22.44 | -6.14 | 4,170 |
| 20261224/18 | 35 | 16 | 9.44 | 7.73 | 17.17 | 11.47 | +0.73 | 4,012 |
| 20261224/19 | 32 | 13 | 11.94 | -14.42 | -2.48 | -9.02 | -0.66 | 4,053 |
| 20261224/20 | 34 | 17 | 9.25 | 17.05 | 26.30 | 21.10 | -2.49 | 3,980 |
| 20261224/21 | 36 | 16 | 8.89 | 0.75 | 9.64 | 4.61 | -0.71 | 3,995 |
| 20261224/21 | 32 | 11 | 0.95 | -2.34 | -1.39 | -1.91 | -5.35 | 3,950 |
| 20261224/22 | 37 | 28 | 11.35 | 84.21 | 95.56 | 89.47 | -6.59 | 4,184 |
| 20261224/23 | 28 | 16 | 5.88 | -4.49 | 1.39 | -1.97 | -3.43 | 4,379 |
| 20261225/00 | 27 | 9 | 7.05 | -14.86 | -7.81 | -11.89 | -1.41 | 4,395 |
| 20261225/01 | 20 | 27 | 6.93 | -20.63 | -13.71 | -17.72 | -2.78 | 4,405 |
| 20261225/02 | 24 | 24 | 7.32 | -65.04 | -57.73 | -61.63 | -5.08 | 4,359 |
| 20261225/03 | 22 | 3 | 2.20 | 10.31 | 12.50 | 11.49 | -3.86 | 4,365 |
| 20261225/03 | 26 | 9 | 5.54 | 18.72 | 24.27 | 20.97 | -5.88 | 4,403 |
| 20261225/04 | 20 | 11 | 7.17 | -16.98 | -9.81 | -14.35 | -0.12 | 4,288 |
| 20261225/05 | 24 | 4 | 8.37 | 10.07 | 18.44 | 13.56 | -3.33 | 4,406 |
| 20261225/06 | 24 | 26 | 10.61 | 9.30 | 19.91 | 13.54 | -3.34 | 4,441 |
| 20261225/07 | 24 | 14 | 7.24 | -8.79 | -1.56 | -5.73 | -0.86 | 4,324 |
| 20261225/08 | 23 | 15 | 6.49 | -15.85 | -9.35 | -13.35 | +1.00 | 4,288 |
| 20261225/08 | 21 | 7 | 2.80 | 5.66 | 8.45 | 6.80 | +1.02 | 4,357 |
| 20261225/09 | 20 | 16 | 8.18 | -31.52 | -23.33 | -28.32 | -1.56 | 4,350 |
| 20261225/10 | 23 | 8 | 8.87 | 4.00 | 12.87 | 8.19 | -2.71 | 4,329 |
| 20261225/11 | 25 | 4 | 6.80 | -15.19 | -8.40 | -12.51 | -1.96 | 4,281 |
| 20261225/12 | 22 | 12 | 5.66 | 4.81 | 10.48 | 7.14 | -3.27 | 4,322 |
| 20261225/13 | 23 | 9 | 4.25 | -48.78 | -44.53 | -47.07 | -5.64 | 4,329 |
| 20261225/17 | 17 | 0 | 3.06 | 13.59 | 16.65 | 14.75 | +nan | 4,343 |
| 20261225/18 | 21 | 8 | 5.10 | -11.70 | -6.61 | -9.72 | -4.37 | 4,341 |
| 20261225/19 | 21 | 7 | 5.31 | -5.49 | -0.18 | -3.08 | -2.15 | 4,363 |
| 20261225/20 | 23 | 10 | 3.54 | -4.52 | -0.99 | -3.19 | -0.15 | 4,320 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.07 | -117.05 | -101.98 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 94.58 | -167.30 | -72.72 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.74 | -69.58 | -67.84 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" gross at least $140M on its 2nd weekend? | 15.19 | -69.51 | -54.32 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.29 | -74.98 | -53.69 |
| Will "Emily in Paris: Season 6" be the top US Netflix show this week? | 3.64 | -53.91 | -50.27 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Will the highest temperature in London be 9°C on December 21? | 7.41 | 56.17 | 63.59 |
| Will 4 Jensen Huang affairs be reported by December 31? | 16.27 | 48.26 | 64.53 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.95 | 68.16 | 70.12 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will Spider-Man die in Avengers: Doomsday? | 11.80 | 74.07 | 85.87 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.32 | 104.65 | 108.97 |
| Will Doumbe win by KO/TKO/DQ? | 14.98 | 122.36 | 137.34 |