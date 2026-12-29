# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 204 (175.5 h of data).
- **Reward:** $1,669.48 (pessimistic $727.78, optimistic $2,226.43).
- **Fill PnL** (marked to mid): $-873.82 on 3,882 fills, $62,239 traded.
- **Net:** $795.66, pessimistic $-146.04. That is about $109 per day (pessimistic $-20).
- **Hours with a positive net:** 129 of 204.

- **Open inventory now:** $4,441.37 across 187 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $475.96, pessimistic $-465.74. Inventory at liquidation $4,121.67 against $4,441.37 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +15.91% (pessimistic -2.92%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $111.30 (pessimistic $44.94, optimistic $158.89).
- **Fill PnL** (marked to mid): $-61.56 on 230 fills, $4,430 traded.
- **Net:** $49.74, pessimistic $-16.62. That is about $59 per day (pessimistic $-20).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/03 | 20 | 11 | 4.70 | -22.88 | -18.18 | -20.79 | -1.06 | 4,340 |
| 20261227/04 | 21 | 13 | 2.47 | -5.80 | -3.33 | -4.78 | -2.97 | 4,218 |
| 20261227/04 | 16 | 0 | 1.65 | 6.80 | 8.45 | 7.44 | +nan | 4,225 |
| 20261227/05 | 19 | 20 | 4.53 | 21.55 | 26.08 | 23.19 | +0.92 | 4,177 |
| 20261227/06 | 21 | 9 | 3.32 | 0.20 | 3.52 | 1.43 | -1.30 | 4,121 |
| 20261227/07 | 22 | 2 | 5.77 | -4.43 | 1.34 | -1.67 | -0.00 | 4,191 |
| 20261227/08 | 22 | 1 | 6.99 | 10.95 | 17.94 | 15.23 | -7.50 | 4,187 |
| 20261227/09 | 21 | 24 | 5.87 | -36.47 | -30.60 | -33.93 | -3.21 | 4,220 |
| 20261227/09 | 17 | 0 | 0.30 | 0.00 | 0.30 | 0.18 | +nan | 4,220 |
| 20261227/10 | 26 | 35 | 7.27 | -2.12 | 5.15 | 1.75 | -1.83 | 4,181 |
| 20261227/11 | 24 | 44 | 6.42 | 11.19 | 17.61 | 13.90 | -0.46 | 4,298 |
| 20261227/12 | 25 | 46 | 14.16 | 10.23 | 24.40 | 16.52 | +0.39 | 4,260 |
| 20261227/13 | 24 | 28 | 7.54 | 10.63 | 18.17 | 13.42 | +0.71 | 4,386 |
| 20261227/14 | 25 | 32 | 7.34 | 8.74 | 16.08 | 11.72 | +0.05 | 4,205 |
| 20261227/15 | 23 | 17 | 6.38 | 5.44 | 11.82 | 8.31 | +0.05 | 4,172 |
| 20261227/15 | 26 | 26 | 7.78 | -42.09 | -34.30 | -38.89 | -0.38 | 4,247 |
| 20261227/16 | 28 | 28 | 10.24 | -17.75 | -7.52 | -13.12 | -0.06 | 4,156 |
| 20261227/17 | 26 | 37 | 13.54 | 24.37 | 37.91 | 30.65 | -0.45 | 4,168 |
| 20261227/18 | 28 | 47 | 7.85 | -94.52 | -86.67 | -91.34 | -0.04 | 4,309 |
| 20261227/19 | 20 | 50 | 27.53 | -0.24 | 27.29 | 5.59 | -1.28 | 4,230 |
| 20261227/20 | 24 | 26 | 4.54 | 5.08 | 9.62 | 6.76 | -0.94 | 4,304 |
| 20261227/20 | 21 | 5 | 0.80 | 1.23 | 2.03 | 1.52 | +1.16 | 4,324 |
| 20261227/21 | 21 | 28 | 6.48 | -0.72 | 5.75 | 2.03 | -1.92 | 4,245 |
| 20261227/22 | 23 | 30 | 4.68 | 10.53 | 15.21 | 12.34 | +0.34 | 4,312 |
| 20261227/23 | 22 | 10 | 5.13 | -2.24 | 2.89 | -0.17 | +0.82 | 4,342 |
| 20261228/00 | 20 | 13 | 4.38 | 7.69 | 12.07 | 9.23 | -0.63 | 4,353 |
| 20261228/01 | 23 | 15 | 4.81 | -15.06 | -10.25 | -13.26 | +0.76 | 4,339 |
| 20261228/02 | 21 | 6 | 1.23 | 14.33 | 15.56 | 14.74 | -1.30 | 4,218 |
| 20261228/08 | 15 | 24 | 6.26 | 19.43 | 25.69 | 21.85 | -1.52 | 4,156 |
| 20261228/09 | 19 | 20 | 6.96 | -1.12 | 5.84 | 1.64 | -1.24 | 4,418 |
| 20261228/10 | 18 | 11 | 3.32 | -10.10 | -6.78 | -8.85 | +0.40 | 4,369 |
| 20261228/11 | 22 | 22 | 8.34 | -4.99 | 3.35 | -1.95 | -0.71 | 4,458 |
| 20261228/12 | 21 | 15 | 7.60 | 33.60 | 41.20 | 36.65 | -0.38 | 4,395 |
| 20261228/13 | 21 | 9 | 1.90 | -10.78 | -8.88 | -10.06 | -2.14 | 4,374 |
| 20261228/13 | 19 | 0 | 0.90 | -1.59 | -0.69 | -1.21 | +nan | 4,372 |
| 20261228/14 | 22 | 6 | 1.79 | 1.84 | 3.63 | 2.63 | +1.24 | 4,394 |
| 20261228/15 | 20 | 15 | 2.38 | 53.18 | 55.55 | 54.18 | -2.21 | 4,382 |
| 20261228/16 | 21 | 7 | 1.70 | -102.87 | -101.17 | -102.15 | +0.33 | 4,256 |
| 20261228/17 | 26 | 9 | 6.42 | -5.50 | 0.93 | -2.90 | -2.05 | 4,233 |
| 20261228/18 | 28 | 8 | 6.14 | 1.71 | 7.85 | 4.41 | -0.07 | 4,274 |
| 20261228/19 | 27 | 0 | 1.42 | 1.60 | 3.02 | 2.22 | +nan | 4,276 |
| 20261228/19 | 26 | 14 | 8.77 | 9.99 | 18.76 | 13.91 | -1.33 | 4,406 |
| 20261228/20 | 24 | 2 | 6.58 | -13.92 | -7.33 | -11.36 | +1.01 | 4,454 |
| 20261228/21 | 22 | 11 | 6.94 | -39.75 | -32.81 | -36.89 | -9.11 | 4,388 |
| 20261228/22 | 19 | 3 | 6.29 | -1.91 | 4.38 | 0.75 | -0.62 | 4,323 |
| 20261228/23 | 18 | 5 | 6.72 | -0.49 | 6.23 | 2.45 | -2.00 | 4,340 |
| 20261229/00 | 18 | 5 | 3.07 | 10.58 | 13.65 | 11.78 | +0.53 | 4,447 |
| 20261229/00 | 16 | 0 | 2.26 | -5.20 | -2.94 | -4.26 | +nan | 4,441 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.72 | -235.34 | -146.63 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.70 | -68.87 | -67.17 |
| Will Trump veto the chip export bill? | 28.38 | -93.91 | -65.53 |
| Will Magnus Carlsen win the 2026 FIDE World Rapid Open Championship? | 0.41 | -59.49 | -59.07 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.15 | -78.28 | -56.13 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.10 | -72.04 | -55.94 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 13.20 | -62.00 | -48.80 |
| Will Paul vs. Doumbe go the distance? | 9.62 | 40.49 | 50.10 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.34 | 20.12 | 50.45 |
| Will the highest temperature in London be 9°C on December 21? | 7.06 | 46.83 | 53.89 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.96 | 71.33 | 75.29 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will 4 Jensen Huang affairs be reported by December 31? | 23.05 | 60.76 | 83.82 |
| Will Doumbe win by KO/TKO/DQ? | 13.94 | 86.54 | 100.47 |