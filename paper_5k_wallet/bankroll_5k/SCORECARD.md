# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 184 (158.3 h of data).
- **Reward:** $1,638.73 (pessimistic $731.00, optimistic $2,205.24).
- **Fill PnL** (marked to mid): $-666.70 on 3,594 fills, $57,400 traded.
- **Net:** $972.03, pessimistic $64.30. That is about $147 per day (pessimistic $10).
- **Hours with a positive net:** 117 of 184.

- **Open inventory now:** $4,275.25 across 170 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $667.51, pessimistic $-240.22. Inventory at liquidation $3,970.73 against $4,275.25 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +19.44% (pessimistic +1.29%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 24 markets with about $2,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $135.63 (pessimistic $56.05, optimistic $172.29).
- **Fill PnL** (marked to mid): $32.83 on 535 fills, $8,982 traded.
- **Net:** $168.45, pessimistic $88.87. That is about $199 per day (pessimistic $105).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/04 | 24 | 10 | 2.97 | -14.80 | -11.83 | -13.60 | -1.22 | 4,397 |
| 20261226/05 | 21 | 13 | 3.64 | 2.19 | 5.83 | 3.61 | +0.09 | 4,291 |
| 20261226/06 | 24 | 7 | 3.67 | 10.45 | 14.12 | 11.85 | +0.77 | 4,373 |
| 20261226/07 | 18 | 25 | 3.78 | -38.65 | -34.86 | -37.17 | -2.38 | 4,414 |
| 20261226/08 | 20 | 7 | 4.20 | -6.80 | -2.60 | -4.97 | -1.69 | 4,411 |
| 20261226/09 | 19 | 10 | 2.13 | -19.84 | -17.71 | -19.05 | -0.93 | 4,400 |
| 20261226/09 | 20 | 4 | 1.14 | 8.95 | 10.09 | 9.42 | +0.15 | 4,410 |
| 20261226/10 | 20 | 3 | 3.66 | 6.44 | 10.11 | 7.94 | -7.34 | 4,399 |
| 20261226/11 | 22 | 8 | 4.27 | 2.49 | 6.76 | 4.08 | -1.08 | 4,454 |
| 20261226/12 | 22 | 9 | 2.82 | -8.08 | -5.26 | -6.89 | -0.78 | 4,485 |
| 20261226/13 | 18 | 17 | 3.46 | -11.29 | -7.83 | -9.91 | +0.68 | 4,328 |
| 20261226/14 | 25 | 39 | 7.12 | -0.07 | 7.05 | 3.41 | -0.55 | 4,313 |
| 20261226/15 | 19 | 0 | 0.76 | -15.59 | -14.83 | -15.31 | +nan | 4,298 |
| 20261226/15 | 23 | 6 | 3.51 | 1.84 | 5.35 | 3.27 | -1.05 | 4,381 |
| 20261226/16 | 21 | 15 | 2.89 | 12.90 | 15.79 | 14.05 | -2.46 | 4,394 |
| 20261226/17 | 22 | 15 | 3.47 | 15.69 | 19.16 | 17.12 | -0.21 | 4,483 |
| 20261226/18 | 21 | 18 | 5.40 | -9.64 | -4.24 | -7.27 | -0.25 | 4,499 |
| 20261226/19 | 20 | 26 | 5.26 | 4.20 | 9.46 | 6.64 | +0.59 | 4,306 |
| 20261226/20 | 20 | 4 | 2.70 | -4.12 | -1.42 | -2.97 | +0.17 | 4,361 |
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
| Will 4 Jensen Huang affairs be reported by December 31? | 19.88 | 59.98 | 79.86 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 20.83 | 60.16 | 80.98 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will Spider-Man die in Avengers: Doomsday? | 11.80 | 74.07 | 85.87 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.32 | 104.65 | 108.97 |
| Will Doumbe win by KO/TKO/DQ? | 14.98 | 122.36 | 137.34 |