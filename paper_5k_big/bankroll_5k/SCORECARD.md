# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 140 (120.3 h of data).
- **Reward:** $1,432.25 (pessimistic $642.00, optimistic $1,943.73).
- **Fill PnL** (marked to mid): $-436.67 on 3,098 fills, $46,688 traded.
- **Net:** $995.58, pessimistic $205.33. That is about $199 per day (pessimistic $41).
- **Hours with a positive net:** 91 of 140.

- **Open inventory now:** $4,203.76 across 165 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $646.14, pessimistic $-144.11. Inventory at liquidation $3,854.32 against $4,203.76 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.91% (pessimistic +4.11%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $97.91 (pessimistic $42.29, optimistic $144.79).
- **Fill PnL** (marked to mid): $-0.01 on 226 fills, $3,879 traded.
- **Net:** $97.90, pessimistic $42.28. That is about $113 per day (pessimistic $49).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/15 | 38 | 17 | 8.05 | -38.72 | -30.67 | -35.33 | -2.94 | 3,913 |
| 20261224/16 | 33 | 14 | 4.56 | -2.01 | 2.55 | 0.07 | -0.83 | 3,834 |
| 20261224/16 | 35 | 17 | 7.96 | 12.83 | 20.79 | 15.84 | +0.40 | 3,792 |
| 20261224/17 | 39 | 27 | 7.42 | -3.96 | 3.46 | -0.75 | -4.24 | 3,901 |
| 20261224/18 | 36 | 19 | 8.42 | 5.21 | 13.63 | 8.60 | +0.75 | 3,856 |
| 20261224/19 | 33 | 6 | 8.69 | -52.87 | -44.18 | -49.07 | +0.41 | 3,890 |
| 20261224/20 | 35 | 23 | 8.07 | -30.69 | -22.62 | -27.32 | -4.16 | 3,881 |
| 20261224/21 | 39 | 12 | 7.23 | -4.59 | 2.64 | -1.68 | -1.52 | 3,798 |
| 20261224/21 | 36 | 6 | 1.25 | 1.16 | 2.42 | 1.73 | -4.40 | 3,782 |
| 20261224/22 | 40 | 31 | 12.83 | 217.50 | 230.33 | 223.51 | -8.80 | 4,201 |
| 20261224/23 | 29 | 15 | 7.11 | -17.42 | -10.32 | -14.55 | -2.93 | 4,391 |
| 20261225/00 | 30 | 5 | 5.91 | -8.37 | -2.47 | -6.00 | -0.50 | 4,336 |
| 20261225/01 | 23 | 18 | 5.86 | -3.90 | 1.95 | -1.42 | -3.50 | 4,309 |
| 20261225/02 | 29 | 21 | 5.77 | -29.18 | -23.40 | -26.83 | -2.69 | 4,184 |
| 20261225/03 | 25 | 3 | 1.52 | 0.02 | 1.54 | 0.61 | -3.79 | 4,219 |
| 20261225/03 | 30 | 0 | 4.65 | 35.25 | 39.90 | 36.99 | +nan | 4,254 |
| 20261225/04 | 24 | 5 | 5.79 | -11.41 | -5.62 | -9.14 | +0.99 | 4,094 |
| 20261225/05 | 30 | 7 | 8.02 | 2.81 | 10.83 | 6.14 | -3.56 | 4,233 |
| 20261225/06 | 29 | 6 | 6.53 | 14.12 | 20.65 | 16.67 | +0.31 | 4,242 |
| 20261225/07 | 29 | 9 | 7.57 | 3.52 | 11.09 | 6.63 | -0.89 | 4,236 |
| 20261225/08 | 24 | 8 | 5.15 | -15.91 | -10.75 | -14.05 | +0.92 | 4,173 |
| 20261225/08 | 24 | 5 | 1.97 | 2.92 | 4.88 | 3.72 | +1.00 | 4,197 |
| 20261225/09 | 25 | 14 | 5.82 | -13.14 | -7.32 | -10.80 | -1.02 | 4,301 |
| 20261225/10 | 28 | 6 | 6.76 | 4.40 | 11.16 | 7.23 | -1.52 | 4,246 |
| 20261225/11 | 28 | 5 | 6.57 | 3.01 | 9.57 | 5.68 | -3.36 | 4,321 |
| 20261225/12 | 25 | 7 | 5.12 | 17.57 | 22.69 | 19.86 | -3.54 | 4,228 |
| 20261225/13 | 26 | 0 | 4.07 | -4.51 | -0.44 | -2.85 | +nan | 4,224 |
| 20261225/17 | 17 | 0 | 2.27 | -1.28 | 0.99 | -0.41 | +nan | 4,223 |
| 20261225/18 | 23 | 0 | 4.30 | -3.79 | 0.51 | -1.93 | +nan | 4,219 |
| 20261225/19 | 22 | 6 | 5.99 | 1.86 | 7.85 | 4.44 | -0.32 | 4,246 |
| 20261225/20 | 26 | 4 | 3.01 | -0.62 | 2.39 | 0.56 | -0.13 | 4,210 |
| 20261225/21 | 22 | 8 | 3.01 | -16.95 | -13.94 | -15.77 | -4.77 | 4,204 |
| 20261225/22 | 24 | 11 | 3.99 | -0.30 | 3.69 | 1.41 | -2.06 | 4,275 |
| 20261225/22 | 20 | 0 | 0.53 | -0.21 | 0.32 | 0.01 | +nan | 4,275 |
| 20261225/23 | 25 | 15 | 4.27 | 16.67 | 20.94 | 18.41 | -0.29 | 4,241 |
| 20261226/00 | 24 | 16 | 4.74 | -12.54 | -7.80 | -9.91 | -2.32 | 4,380 |
| 20261226/01 | 28 | 7 | 5.29 | 2.44 | 7.73 | 4.82 | -0.68 | 4,418 |
| 20261226/02 | 24 | 16 | 3.88 | -2.42 | 1.46 | -0.78 | +0.48 | 4,460 |
| 20261226/03 | 28 | 25 | 3.94 | 10.83 | 14.77 | 12.30 | +0.71 | 4,578 |
| 20261226/04 | 27 | 4 | 1.01 | 5.82 | 6.83 | 6.22 | +0.06 | 4,369 |
| 20261226/04 | 28 | 11 | 2.82 | -10.52 | -7.70 | -9.33 | -0.26 | 4,237 |
| 20261226/05 | 27 | 16 | 6.61 | -6.69 | -0.08 | -3.99 | -0.81 | 4,249 |
| 20261226/06 | 28 | 14 | 5.39 | 23.74 | 29.13 | 25.97 | +0.13 | 4,256 |
| 20261226/07 | 22 | 28 | 5.84 | -1.28 | 4.57 | 1.14 | -0.24 | 4,308 |
| 20261226/08 | 24 | 17 | 5.86 | -33.00 | -27.14 | -30.43 | -1.81 | 4,319 |
| 20261226/09 | 24 | 8 | 3.50 | -3.61 | -0.11 | -2.23 | +0.07 | 4,228 |
| 20261226/09 | 23 | 7 | 1.22 | 6.88 | 8.10 | 7.34 | +0.68 | 4,233 |
| 20261226/10 | 22 | 1 | 4.68 | 8.89 | 13.57 | 11.75 | -9.50 | 4,204 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.16 | -130.71 | -116.55 |
| Will Variational launch a token by December 31, 2026? | 12.86 | -94.33 | -81.47 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 76.82 | -133.59 | -56.76 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |
| Will Paul vs. Doumbe go the distance? | 11.09 | 119.42 | 130.51 |
| Will Doumbe win by KO/TKO/DQ? | 17.25 | 183.84 | 201.09 |