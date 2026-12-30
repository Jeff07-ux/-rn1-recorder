# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 227 (196.0 h of data).
- **Reward:** $1,726.05 (pessimistic $749.75, optimistic $2,304.37).
- **Fill PnL** (marked to mid): $-905.45 on 3,935 fills, $63,628 traded.
- **Net:** $820.60, pessimistic $-155.70. That is about $100 per day (pessimistic $-19).
- **Hours with a positive net:** 145 of 227.

- **Open inventory now:** $4,429.41 across 190 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $506.30, pessimistic $-470.00. Inventory at liquidation $4,115.11 against $4,429.41 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +16.41% (pessimistic -3.11%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $58.82 (pessimistic $22.90, optimistic $81.26).
- **Fill PnL** (marked to mid): $-36.82 on 53 fills, $1,388 traded.
- **Net:** $22.00, pessimistic $-13.92. That is about $25 per day (pessimistic $-16).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261229/01 | 15 | 2 | 2.30 | 5.85 | 8.15 | 6.63 | -4.61 | 4,430 |
| 20261229/02 | 14 | 0 | 2.09 | -0.65 | 1.43 | 0.24 | +nan | 4,430 |
| 20261229/03 | 16 | 0 | 2.72 | -2.07 | 0.65 | -1.06 | +nan | 4,427 |
| 20261229/04 | 15 | 14 | 11.34 | 3.23 | 14.58 | 7.94 | -0.02 | 4,563 |
| 20261229/05 | 14 | 4 | 4.88 | -4.32 | 0.56 | -2.47 | -0.34 | 4,624 |
| 20261229/05 | 13 | 0 | 0.16 | 0.13 | 0.29 | 0.20 | +nan | 4,624 |
| 20261229/06 | 16 | 2 | 4.08 | -9.35 | -5.27 | -8.19 | +0.35 | 4,612 |
| 20261229/07 | 15 | 2 | 2.52 | 3.48 | 6.00 | 4.34 | +0.79 | 4,648 |
| 20261229/08 | 14 | 0 | 1.53 | 0.80 | 2.33 | 1.39 | +nan | 4,649 |
| 20261229/09 | 14 | 4 | 1.81 | -0.39 | 1.42 | 0.59 | +0.03 | 4,604 |
| 20261229/10 | 12 | 1 | 1.86 | -5.35 | -3.49 | -4.82 | +6.50 | 4,612 |
| 20261229/11 | 11 | 1 | 0.82 | 2.39 | 3.22 | 2.59 | -0.00 | 4,598 |
| 20261229/18 | 10 | 4 | 1.92 | -0.83 | 1.09 | 0.09 | +0.50 | 4,514 |
| 20261229/19 | 11 | 1 | 1.35 | -11.26 | -9.90 | -10.79 | -1.50 | 4,459 |
| 20261229/20 | 13 | 6 | 1.97 | 0.84 | 2.81 | 1.63 | -6.18 | 4,474 |
| 20261229/21 | 11 | 0 | 0.72 | -6.06 | -5.34 | -5.79 | +nan | 4,468 |
| 20261229/22 | 9 | 0 | 1.20 | 1.23 | 2.43 | 1.68 | +nan | 4,469 |
| 20261229/23 | 11 | 0 | 0.52 | -0.67 | -0.15 | -0.48 | +nan | 4,469 |
| 20261229/23 | 10 | 1 | 1.18 | 1.15 | 2.34 | 1.63 | +0.50 | 4,448 |
| 20261230/00 | 13 | 4 | 3.76 | 0.48 | 4.24 | 2.19 | +0.33 | 4,519 |
| 20261230/01 | 12 | 2 | 2.36 | -4.36 | -2.01 | -3.40 | -0.63 | 4,456 |
| 20261230/02 | 16 | 3 | 2.83 | -3.98 | -1.14 | -2.95 | -4.25 | 4,524 |
| 20261230/03 | 19 | 2 | 2.64 | -1.94 | 0.70 | -0.86 | +0.25 | 4,429 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.72 | -235.34 | -146.63 |
| Will Trump veto the chip export bill? | 28.38 | -98.43 | -70.06 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.70 | -68.87 | -67.17 |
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
| Will 4 Jensen Huang affairs be reported by December 31? | 25.46 | 54.19 | 79.65 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Doumbe win by KO/TKO/DQ? | 13.94 | 86.54 | 100.47 |