# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 115 (98.5 h of data).
- **Reward:** $1,308.19 (pessimistic $594.14, optimistic $1,757.12).
- **Fill PnL** (marked to mid): $-481.38 on 2,593 fills, $40,397 traded.
- **Net:** $826.81, pessimistic $112.77. That is about $201 per day (pessimistic $27).
- **Hours with a positive net:** 75 of 115.

- **Open inventory now:** $4,440.99 across 153 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $510.99, pessimistic $-203.05. Inventory at liquidation $4,125.17 against $4,440.99 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +16.54% (pessimistic +2.26%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 24 markets with about $2,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $170.69 (pessimistic $73.36, optimistic $247.27).
- **Fill PnL** (marked to mid): $-24.18 on 354 fills, $6,203 traded.
- **Net:** $146.51, pessimistic $49.18. That is about $173 per day (pessimistic $58).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/10 | 27 | 15 | 7.34 | -36.76 | -29.42 | -33.82 | -9.29 | 4,089 |
| 20261223/11 | 31 | 13 | 8.30 | -1.50 | 6.80 | 1.95 | +0.68 | 4,093 |
| 20261223/12 | 26 | 7 | 8.37 | 6.04 | 14.41 | 9.52 | -1.56 | 4,138 |
| 20261223/13 | 31 | 7 | 8.57 | -12.26 | -3.69 | -8.48 | -23.50 | 4,153 |
| 20261223/14 | 29 | 18 | 6.56 | -50.60 | -44.04 | -47.71 | -1.11 | 4,229 |
| 20261223/14 | 31 | 13 | 4.82 | 3.42 | 8.24 | 5.66 | +0.17 | 4,052 |
| 20261223/15 | 32 | 29 | 10.87 | -52.64 | -41.77 | -47.83 | -1.89 | 3,999 |
| 20261223/16 | 32 | 29 | 11.17 | 5.51 | 16.67 | 10.43 | -2.14 | 4,004 |
| 20261223/17 | 32 | 8 | 11.54 | 2.71 | 14.25 | 8.04 | -1.87 | 3,954 |
| 20261223/18 | 35 | 7 | 11.90 | -1.45 | 10.45 | 4.01 | +1.77 | 3,970 |
| 20261223/19 | 35 | 18 | 11.91 | 0.81 | 12.73 | 5.82 | -0.87 | 3,980 |
| 20261223/19 | 25 | 1 | 0.48 | 0.67 | 1.15 | 0.88 | +4.00 | 3,986 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.07 | -117.05 | -101.98 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.74 | -69.58 | -67.84 |
| Will "Avengers: Doomsday" gross at least $140M on its 2nd weekend? | 13.02 | -76.04 | -63.02 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.29 | -74.98 | -53.69 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 90.17 | -139.00 | -48.83 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Will the highest temperature in Madrid be 12°C on December 22? | 1.03 | -37.98 | -36.95 |
| Will the highest temperature in London be 9°C on December 21? | 7.41 | 56.17 | 63.59 |
| Will 4 Jensen Huang affairs be reported by December 31? | 15.76 | 48.26 | 64.02 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.95 | 68.16 | 70.12 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will Spider-Man die in Avengers: Doomsday? | 11.80 | 74.07 | 85.87 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.32 | 104.65 | 108.97 |
| Will Doumbe win by KO/TKO/DQ? | 14.98 | 122.36 | 137.34 |