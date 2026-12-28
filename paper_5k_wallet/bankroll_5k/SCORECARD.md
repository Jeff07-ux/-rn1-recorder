# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 203 (174.5 h of data).
- **Reward:** $1,730.74 (pessimistic $766.75, optimistic $2,331.99).
- **Fill PnL** (marked to mid): $-768.20 on 3,809 fills, $61,188 traded.
- **Net:** $962.54, pessimistic $-1.45. That is about $132 per day (pessimistic $-0).
- **Hours with a positive net:** 128 of 203.

- **Open inventory now:** $4,363.90 across 182 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $629.06, pessimistic $-334.93. Inventory at liquidation $4,030.42 against $4,363.90 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.25% (pessimistic -0.03%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $113.66 (pessimistic $44.44, optimistic $153.56).
- **Fill PnL** (marked to mid): $-59.34 on 310 fills, $5,420 traded.
- **Net:** $54.31, pessimistic $-14.90. That is about $64 per day (pessimistic $-18).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/23 | 22 | 8 | 2.28 | 11.15 | 13.43 | 11.98 | -2.44 | 4,366 |
| 20261227/00 | 21 | 5 | 5.20 | -4.38 | 0.82 | -2.65 | -2.88 | 4,372 |
| 20261227/01 | 19 | 0 | 6.44 | 3.87 | 10.31 | 6.03 | +nan | 4,376 |
| 20261227/02 | 21 | 5 | 3.09 | 1.71 | 4.80 | 2.99 | -1.83 | 4,359 |
| 20261227/03 | 21 | 10 | 5.64 | -21.24 | -15.60 | -18.55 | -3.51 | 4,389 |
| 20261227/04 | 23 | 20 | 2.97 | -14.46 | -11.49 | -13.26 | -1.60 | 4,260 |
| 20261227/04 | 20 | 0 | 1.67 | 5.36 | 7.03 | 6.05 | +nan | 4,266 |
| 20261227/05 | 23 | 20 | 6.18 | 21.61 | 27.79 | 23.88 | +0.54 | 4,215 |
| 20261227/06 | 24 | 11 | 4.84 | -3.18 | 1.65 | -1.23 | +0.41 | 4,185 |
| 20261227/07 | 25 | 6 | 3.49 | 0.60 | 4.09 | 2.03 | -0.17 | 4,184 |
| 20261227/08 | 26 | 1 | 6.21 | 4.25 | 10.47 | 6.80 | +1.00 | 4,188 |
| 20261227/09 | 25 | 21 | 4.51 | -11.39 | -6.87 | -9.65 | -3.06 | 4,261 |
| 20261227/09 | 21 | 0 | 0.25 | 0.00 | 0.25 | 0.16 | +nan | 4,261 |
| 20261227/10 | 31 | 36 | 7.15 | -3.94 | 3.21 | -0.71 | -1.73 | 4,292 |
| 20261227/11 | 27 | 50 | 7.56 | 3.48 | 11.03 | 6.58 | -1.22 | 4,254 |
| 20261227/12 | 29 | 47 | 10.53 | 33.26 | 43.79 | 37.50 | +0.27 | 4,283 |
| 20261227/13 | 27 | 27 | 6.15 | 24.54 | 30.69 | 26.75 | +0.16 | 4,269 |
| 20261227/14 | 28 | 32 | 5.96 | 9.68 | 15.64 | 12.07 | +0.13 | 4,206 |
| 20261227/15 | 25 | 13 | 5.80 | 1.01 | 6.81 | 3.47 | -0.29 | 4,192 |
| 20261227/15 | 27 | 15 | 6.63 | -27.65 | -21.02 | -25.07 | -0.28 | 4,153 |
| 20261227/16 | 30 | 11 | 7.46 | -3.59 | 3.88 | -0.47 | +0.35 | 4,143 |
| 20261227/17 | 28 | 28 | 14.25 | 32.13 | 46.38 | 38.90 | -0.43 | 4,149 |
| 20261227/18 | 29 | 51 | 8.71 | -67.99 | -59.28 | -64.30 | -0.53 | 4,219 |
| 20261227/19 | 22 | 51 | 3.64 | -13.03 | -9.39 | -11.47 | -3.86 | 4,401 |
| 20261227/20 | 24 | 33 | 4.11 | 4.78 | 8.90 | 6.25 | -1.43 | 4,391 |
| 20261227/20 | 22 | 2 | 1.01 | 1.41 | 2.42 | 1.79 | +0.72 | 4,368 |
| 20261227/21 | 22 | 23 | 6.98 | 43.22 | 50.20 | 46.23 | -2.05 | 4,303 |
| 20261227/22 | 25 | 20 | 4.91 | -6.67 | -1.77 | -4.61 | -0.78 | 4,326 |
| 20261227/23 | 24 | 17 | 4.64 | -0.59 | 4.06 | 1.18 | -0.63 | 4,275 |
| 20261228/00 | 22 | 13 | 3.09 | 3.62 | 6.71 | 4.61 | -0.63 | 4,454 |
| 20261228/01 | 26 | 13 | 4.82 | -2.15 | 2.67 | -0.24 | +0.78 | 4,494 |
| 20261228/02 | 22 | 7 | 1.05 | 5.60 | 6.65 | 5.97 | -0.98 | 4,418 |
| 20261228/08 | 18 | 32 | 6.81 | -45.13 | -38.31 | -42.38 | -1.36 | 4,388 |
| 20261228/09 | 19 | 19 | 6.40 | -13.62 | -7.22 | -10.62 | -0.70 | 4,526 |
| 20261228/10 | 20 | 14 | 3.96 | 6.68 | 10.64 | 8.10 | +0.09 | 4,395 |
| 20261228/11 | 24 | 12 | 10.06 | -15.73 | -5.66 | -11.97 | -1.46 | 4,480 |
| 20261228/12 | 25 | 10 | 7.24 | 23.05 | 30.29 | 25.97 | -0.51 | 4,395 |
| 20261228/13 | 25 | 6 | 2.87 | -11.22 | -8.35 | -10.09 | -2.45 | 4,337 |
| 20261228/13 | 24 | 7 | 1.08 | -1.05 | 0.03 | -0.58 | -0.26 | 4,356 |
| 20261228/14 | 27 | 9 | 2.78 | 5.31 | 8.08 | 6.53 | +0.44 | 4,442 |
| 20261228/15 | 26 | 12 | 2.93 | 23.34 | 26.28 | 24.54 | -2.23 | 4,436 |
| 20261228/16 | 24 | 9 | 2.43 | -28.92 | -26.49 | -27.92 | +0.17 | 4,470 |
| 20261228/17 | 28 | 4 | 4.95 | -1.48 | 3.47 | 0.38 | -1.03 | 4,291 |
| 20261228/18 | 28 | 11 | 7.12 | -11.42 | -4.30 | -9.86 | -4.90 | 4,267 |
| 20261228/19 | 26 | 0 | 1.10 | -2.83 | -1.73 | -2.36 | +nan | 4,264 |
| 20261228/19 | 27 | 13 | 7.95 | 6.37 | 14.32 | 9.91 | -0.89 | 4,351 |
| 20261228/20 | 26 | 15 | 8.64 | 4.19 | 12.84 | 7.75 | -0.78 | 4,438 |
| 20261228/21 | 23 | 9 | 6.72 | -46.12 | -39.40 | -43.50 | -10.69 | 4,364 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.07 | -117.05 | -101.98 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.74 | -69.58 | -67.84 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 97.78 | -165.02 | -67.25 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 21.29 | -74.98 | -53.69 |
| Will "Emily in Paris: Season 6" be the top US Netflix show this week? | 3.64 | -53.91 | -50.27 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Will "Avengers: Doomsday" gross at least $140M on its 2nd weekend? | 15.23 | -60.34 | -45.11 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.95 | 68.16 | 70.12 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.07 | 57.06 | 78.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 21.59 | 63.73 | 85.32 |
| Will Spider-Man die in Avengers: Doomsday? | 11.80 | 74.07 | 85.87 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.32 | 104.65 | 108.97 |
| Will Doumbe win by KO/TKO/DQ? | 14.98 | 122.36 | 137.34 |