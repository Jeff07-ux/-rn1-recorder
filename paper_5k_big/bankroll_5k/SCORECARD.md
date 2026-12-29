# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 203 (174.5 h of data).
- **Reward:** $1,770.35 (pessimistic $778.09, optimistic $2,377.85).
- **Fill PnL** (marked to mid): $-573.08 on 4,095 fills, $63,954 traded.
- **Net:** $1,197.28, pessimistic $205.01. That is about $165 per day (pessimistic $28).
- **Hours with a positive net:** 134 of 203.

- **Open inventory now:** $4,659.66 across 187 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $844.89, pessimistic $-147.38. Inventory at liquidation $4,307.27 against $4,659.66 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +23.95% (pessimistic +4.10%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $126.17 (pessimistic $50.94, optimistic $177.93).
- **Fill PnL** (marked to mid): $-82.09 on 277 fills, $5,031 traded.
- **Net:** $44.09, pessimistic $-31.15. That is about $52 per day (pessimistic $-37).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/03 | 18 | 8 | 3.01 | -39.38 | -36.36 | -38.21 | -3.54 | 4,448 |
| 20261227/04 | 21 | 13 | 2.53 | -31.89 | -29.36 | -30.87 | -2.53 | 4,339 |
| 20261227/04 | 17 | 1 | 1.47 | 6.71 | 8.18 | 7.29 | +0.50 | 4,342 |
| 20261227/05 | 19 | 22 | 5.55 | 23.80 | 29.34 | 25.87 | +0.45 | 4,225 |
| 20261227/06 | 22 | 7 | 5.13 | 8.67 | 13.80 | 10.63 | +0.40 | 4,224 |
| 20261227/07 | 22 | 2 | 4.69 | -3.82 | 0.87 | -1.65 | +2.15 | 4,216 |
| 20261227/08 | 23 | 2 | 6.65 | 9.98 | 16.63 | 13.35 | -1.05 | 4,214 |
| 20261227/09 | 22 | 26 | 5.53 | -20.38 | -14.85 | -17.96 | -4.25 | 4,351 |
| 20261227/09 | 18 | 0 | 0.28 | 0.00 | 0.28 | 0.17 | +nan | 4,351 |
| 20261227/10 | 30 | 23 | 5.57 | 6.86 | 12.43 | 9.32 | -0.94 | 4,314 |
| 20261227/11 | 25 | 49 | 7.38 | 13.61 | 20.99 | 16.68 | +0.14 | 4,323 |
| 20261227/12 | 26 | 48 | 13.37 | 23.39 | 36.76 | 28.93 | +0.39 | 4,269 |
| 20261227/13 | 25 | 32 | 8.66 | -2.90 | 5.76 | 0.54 | +0.95 | 4,223 |
| 20261227/14 | 27 | 30 | 8.81 | 20.22 | 29.03 | 23.93 | +0.03 | 4,197 |
| 20261227/15 | 23 | 22 | 7.67 | 14.37 | 22.04 | 17.86 | -0.06 | 4,257 |
| 20261227/15 | 24 | 24 | 8.81 | -55.21 | -46.40 | -51.55 | -0.33 | 4,334 |
| 20261227/16 | 26 | 34 | 12.66 | -21.29 | -8.63 | -15.69 | +0.22 | 4,236 |
| 20261227/17 | 25 | 22 | 8.80 | 19.75 | 28.56 | 22.90 | -0.51 | 4,228 |
| 20261227/18 | 27 | 55 | 9.13 | -83.68 | -74.55 | -79.85 | +0.41 | 4,275 |
| 20261227/19 | 20 | 55 | 12.58 | 5.70 | 18.28 | 8.61 | -1.90 | 4,304 |
| 20261227/20 | 24 | 30 | 5.64 | 8.27 | 13.91 | 10.40 | -1.44 | 4,396 |
| 20261227/20 | 22 | 4 | 1.20 | 3.71 | 4.92 | 4.23 | -2.54 | 4,380 |
| 20261227/21 | 22 | 29 | 6.78 | 1.68 | 8.45 | 4.71 | -1.42 | 4,355 |
| 20261227/22 | 24 | 37 | 4.64 | 23.20 | 27.85 | 25.05 | +0.62 | 4,382 |
| 20261227/23 | 23 | 22 | 5.73 | 4.60 | 10.33 | 6.91 | -0.84 | 4,366 |
| 20261228/00 | 21 | 13 | 4.72 | -4.22 | 0.50 | -2.58 | -0.36 | 4,433 |
| 20261228/01 | 23 | 18 | 5.39 | 0.01 | 5.40 | 2.03 | +0.85 | 4,365 |
| 20261228/02 | 21 | 7 | 1.08 | 6.62 | 7.70 | 6.98 | -0.63 | 4,380 |
| 20261228/08 | 16 | 36 | 7.58 | -54.27 | -46.68 | -51.34 | -1.25 | 4,301 |
| 20261228/09 | 19 | 21 | 8.40 | -10.63 | -2.23 | -6.80 | -0.58 | 4,493 |
| 20261228/10 | 19 | 13 | 4.48 | 3.79 | 8.27 | 5.46 | +0.47 | 4,450 |
| 20261228/11 | 21 | 27 | 14.26 | -0.30 | 13.96 | 5.19 | -0.79 | 4,476 |
| 20261228/12 | 23 | 16 | 9.71 | 34.37 | 44.09 | 38.37 | -0.44 | 4,499 |
| 20261228/13 | 23 | 8 | 2.22 | -15.11 | -12.89 | -14.22 | -1.96 | 4,418 |
| 20261228/13 | 20 | 5 | 1.00 | -2.41 | -1.40 | -1.95 | -0.33 | 4,443 |
| 20261228/14 | 22 | 4 | 2.19 | -7.01 | -4.82 | -6.18 | -0.52 | 4,468 |
| 20261228/15 | 22 | 10 | 3.37 | 2.60 | 5.97 | 3.98 | -1.11 | 4,521 |
| 20261228/16 | 20 | 13 | 2.45 | -7.46 | -5.01 | -6.46 | -0.48 | 4,582 |
| 20261228/17 | 23 | 7 | 5.65 | 8.59 | 14.25 | 10.80 | -2.48 | 4,495 |
| 20261228/18 | 25 | 10 | 4.79 | -28.85 | -24.06 | -27.08 | -2.83 | 4,519 |
| 20261228/19 | 22 | 0 | 0.92 | -0.72 | 0.20 | -0.37 | +nan | 4,519 |
| 20261228/19 | 22 | 8 | 8.49 | 24.86 | 33.35 | 28.58 | -1.37 | 4,602 |
| 20261228/20 | 21 | 4 | 6.13 | -13.18 | -7.06 | -10.65 | +0.83 | 4,598 |
| 20261228/21 | 20 | 11 | 6.30 | -17.45 | -11.14 | -14.69 | -12.05 | 4,486 |
| 20261228/22 | 16 | 11 | 8.03 | -2.90 | 5.13 | 0.57 | -2.20 | 4,494 |
| 20261228/23 | 15 | 5 | 7.62 | 0.00 | 7.62 | 3.14 | -2.00 | 4,511 |
| 20261229/00 | 17 | 7 | 3.68 | -4.99 | -1.30 | -3.58 | +0.53 | 4,668 |
| 20261229/00 | 15 | 1 | 1.96 | 1.96 | 3.92 | 2.75 | -0.00 | 4,660 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 14.16 | -130.71 | -116.55 |
| Will Variational launch a token by December 31, 2026? | 12.86 | -94.33 | -81.47 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.77 | -84.50 | -69.73 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.92 | -69.58 | -67.66 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 77.51 | -133.66 | -56.16 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 20.51 | -69.64 | -49.13 |
| Will the highest temperature in London be 9°C on December 21? | 8.08 | 59.35 | 67.43 |
| Will the highest temperature in Shanghai be 13°C on December 22? | 1.96 | 68.16 | 70.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 24.54 | 55.92 | 80.47 |
| Will the highest temperature in Singapore be 31°C on December 22? | 0.51 | 83.92 | 84.43 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 4.44 | 107.39 | 111.83 |
| Will Paul vs. Doumbe go the distance? | 11.09 | 119.42 | 130.51 |
| Will Doumbe win by KO/TKO/DQ? | 17.25 | 183.84 | 201.09 |