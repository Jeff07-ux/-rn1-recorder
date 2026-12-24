# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 106 (90.4 h of data).
- **Reward:** $1,298.45 (pessimistic $591.45, optimistic $1,729.47).
- **Fill PnL** (marked to mid): $-305.63 on 2,744 fills, $42,852 traded.
- **Net:** $992.81, pessimistic $285.82. That is about $263 per day (pessimistic $76).
- **Hours with a positive net:** 71 of 106.

- **Open inventory now:** $4,371.18 across 152 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $608.48, pessimistic $-98.51. Inventory at liquidation $3,986.85 against $4,371.18 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.86% (pessimistic +5.72%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $207.61 (pessimistic $91.24, optimistic $286.91).
- **Fill PnL** (marked to mid): $65.59 on 366 fills, $7,219 traded.
- **Net:** $273.20, pessimistic $156.83. That is about $325 per day (pessimistic $187).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/02 | 31 | 8 | 6.85 | -14.63 | -7.78 | -11.79 | -1.42 | 3,504 |
| 20261223/03 | 27 | 1 | 3.93 | -7.46 | -3.53 | -5.69 | -2.75 | 3,550 |
| 20261223/04 | 33 | 32 | 13.02 | 0.12 | 13.14 | 5.63 | -1.40 | 3,801 |
| 20261223/05 | 23 | 23 | 12.89 | -27.41 | -14.51 | -22.16 | -0.52 | 3,918 |
| 20261223/06 | 25 | 41 | 15.97 | -46.62 | -30.65 | -39.85 | -2.22 | 3,931 |
| 20261223/07 | 31 | 60 | 13.23 | 39.00 | 52.23 | 44.88 | -0.61 | 3,898 |
| 20261223/08 | 33 | 27 | 12.50 | 60.29 | 72.79 | 65.49 | -0.61 | 3,881 |
| 20261223/09 | 26 | 1 | 1.94 | -3.91 | -1.97 | -3.03 | -0.40 | 3,918 |
| 20261223/09 | 30 | 14 | 10.08 | 9.62 | 19.70 | 13.84 | -0.33 | 3,996 |
| 20261223/10 | 27 | 16 | 8.49 | -46.22 | -37.73 | -42.77 | -9.08 | 4,058 |
| 20261223/11 | 32 | 17 | 10.33 | -9.50 | 0.82 | -4.90 | -0.69 | 4,054 |
| 20261223/12 | 29 | 12 | 10.09 | 1.52 | 11.61 | 5.96 | -2.33 | 4,051 |
| 20261223/13 | 35 | 15 | 11.19 | -20.27 | -9.08 | -15.32 | -10.60 | 4,131 |
| 20261223/14 | 32 | 18 | 7.30 | -48.33 | -41.02 | -45.28 | +0.35 | 4,224 |
| 20261223/14 | 34 | 27 | 5.20 | 34.64 | 39.84 | 37.00 | +0.42 | 4,065 |
| 20261223/15 | 35 | 46 | 11.64 | -66.14 | -54.51 | -60.97 | -2.87 | 3,945 |
| 20261223/16 | 35 | 77 | 12.87 | -28.23 | -15.35 | -22.63 | -2.89 | 3,846 |
| 20261223/17 | 34 | 7 | 13.99 | 9.91 | 23.90 | 16.93 | -1.93 | 3,784 |
| 20261223/18 | 38 | 3 | 13.94 | -7.67 | 6.27 | -1.33 | +2.18 | 3,757 |
| 20261223/19 | 34 | 15 | 11.97 | -0.45 | 11.51 | 4.52 | -0.79 | 3,752 |
| 20261223/19 | 26 | 1 | 0.74 | 0.94 | 1.68 | 1.31 | +4.00 | 3,758 |
| 20261223/20 | 38 | 12 | 14.23 | -23.53 | -9.30 | -17.15 | +0.04 | 3,704 |
| 20261223/21 | 38 | 35 | 16.60 | 6.25 | 22.85 | 14.07 | -0.65 | 3,754 |
| 20261223/22 | 41 | 24 | 14.16 | -26.97 | -12.81 | -20.76 | +0.14 | 3,748 |
| 20261223/23 | 32 | 12 | 11.68 | 25.32 | 37.00 | 30.58 | -2.45 | 3,836 |
| 20261224/00 | 30 | 13 | 15.09 | -33.72 | -18.63 | -26.32 | +0.99 | 3,742 |
| 20261224/01 | 28 | 8 | 5.83 | 3.06 | 8.89 | 5.61 | -0.29 | 3,824 |
| 20261224/01 | 32 | 10 | 8.57 | 10.99 | 19.57 | 14.75 | -3.21 | 3,691 |
| 20261224/02 | 33 | 12 | 12.03 | -24.69 | -12.66 | -19.10 | -1.29 | 3,871 |
| 20261224/03 | 35 | 1 | 12.25 | -3.46 | 8.80 | 1.81 | +1.00 | 3,851 |
| 20261224/04 | 34 | 15 | 12.14 | -2.86 | 9.28 | 2.84 | -0.88 | 3,878 |
| 20261224/05 | 33 | 32 | 10.20 | 15.41 | 25.62 | 19.90 | -1.55 | 3,856 |
| 20261224/06 | 35 | 8 | 8.60 | 9.10 | 17.71 | 12.78 | +0.99 | 3,913 |
| 20261224/10 | 26 | 0 | 0.27 | 7.49 | 7.76 | 7.59 | +nan | 3,921 |
| 20261224/11 | 34 | 16 | 9.44 | -23.21 | -13.77 | -19.13 | -2.94 | 3,881 |
| 20261224/12 | 34 | 17 | 10.90 | -8.87 | 2.03 | -4.07 | +0.27 | 3,778 |
| 20261224/13 | 32 | 15 | 5.42 | 6.01 | 11.43 | 8.21 | +0.74 | 3,943 |
| 20261224/14 | 33 | 12 | 7.99 | 19.29 | 27.27 | 22.76 | -3.86 | 3,803 |
| 20261224/15 | 35 | 17 | 8.31 | -34.91 | -26.60 | -31.42 | -3.16 | 3,964 |
| 20261224/16 | 32 | 19 | 4.95 | -2.64 | 2.32 | -0.30 | -0.74 | 3,890 |
| 20261224/16 | 33 | 22 | 7.48 | 14.57 | 22.04 | 17.51 | +0.46 | 3,865 |
| 20261224/17 | 36 | 38 | 9.24 | -48.52 | -39.28 | -44.56 | -3.93 | 3,980 |
| 20261224/18 | 37 | 16 | 9.46 | -5.05 | 4.41 | -1.04 | +0.89 | 4,002 |
| 20261224/19 | 33 | 9 | 10.52 | -47.49 | -36.97 | -42.94 | -1.52 | 4,051 |
| 20261224/20 | 35 | 15 | 8.32 | -0.28 | 8.04 | 3.11 | -1.14 | 4,040 |
| 20261224/21 | 36 | 15 | 7.66 | -2.14 | 5.51 | 1.00 | -0.66 | 4,019 |
| 20261224/21 | 33 | 13 | 1.13 | -9.18 | -8.05 | -8.71 | -5.04 | 4,012 |
| 20261224/22 | 37 | 31 | 10.14 | 201.35 | 211.49 | 205.97 | -10.95 | 4,371 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Variational launch a token by December 31, 2026? | 12.97 | -102.59 | -89.62 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 74.03 | -158.83 | -84.80 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.98 | -95.13 | -79.16 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.81 | -69.58 | -67.77 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.53 | -72.04 | -50.52 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will "Avengers: Doomsday" gross at least $140M on its 2nd weekend? | 11.10 | -56.53 | -45.43 |
| Will 4 Jensen Huang affairs be reported by December 31? | 16.92 | 48.37 | 65.29 |
| Will the highest temperature in London be 9°C on December 21? | 7.90 | 59.35 | 67.26 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.99 | 68.16 | 70.15 |
| Will "Ultimate Christmas - Bing Crosby" be the Billboard 200 #1 album for the we | 11.37 | 58.79 | 70.16 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.43 | 107.39 | 111.82 |
| Will Paul vs. Doumbe go the distance? | 8.97 | 103.48 | 112.45 |
| Will Doumbe win by KO/TKO/DQ? | 15.82 | 131.92 | 147.75 |