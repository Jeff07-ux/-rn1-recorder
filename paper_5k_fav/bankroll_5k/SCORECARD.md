# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 184 (158.5 h of data).
- **Reward:** $1,573.72 (pessimistic $688.68, optimistic $2,087.72).
- **Fill PnL** (marked to mid): $-807.55 on 3,696 fills, $58,774 traded.
- **Net:** $766.18, pessimistic $-118.87. That is about $116 per day (pessimistic $-18).
- **Hours with a positive net:** 116 of 184.

- **Open inventory now:** $4,217.72 across 172 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $467.28, pessimistic $-417.77. Inventory at liquidation $3,918.82 against $4,217.72 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +15.32% (pessimistic -2.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.5 h of data).
- **Reward:** $170.35 (pessimistic $67.99, optimistic $193.08).
- **Fill PnL** (marked to mid): $-95.01 on 559 fills, $10,037 traded.
- **Net:** $75.34, pessimistic $-27.02. That is about $88 per day (pessimistic $-32).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/07 | 16 | 21 | 3.94 | -7.65 | -3.71 | -6.14 | -0.40 | 4,484 |
| 20261226/08 | 19 | 16 | 5.09 | -17.96 | -12.87 | -15.74 | -1.83 | 4,304 |
| 20261226/09 | 19 | 11 | 2.59 | -13.75 | -11.16 | -12.81 | -0.30 | 4,515 |
| 20261226/09 | 19 | 5 | 1.11 | 8.70 | 9.82 | 9.17 | +0.30 | 4,352 |
| 20261226/10 | 20 | 2 | 5.85 | 2.38 | 8.23 | 5.64 | -9.43 | 4,316 |
| 20261226/11 | 18 | 7 | 3.70 | 1.12 | 4.83 | 2.52 | -0.65 | 4,379 |
| 20261226/12 | 19 | 9 | 4.04 | -7.98 | -3.94 | -6.21 | +0.87 | 4,466 |
| 20261226/13 | 17 | 11 | 2.27 | -8.18 | -5.92 | -7.28 | -0.11 | 4,445 |
| 20261226/14 | 22 | 36 | 5.60 | -4.49 | 1.11 | -2.07 | -0.40 | 4,219 |
| 20261226/15 | 16 | 0 | 0.93 | -1.44 | -0.50 | -1.06 | +nan | 4,217 |
| 20261226/15 | 21 | 6 | 3.77 | 8.12 | 11.88 | 9.78 | -1.81 | 4,239 |
| 20261226/16 | 22 | 12 | 3.55 | 1.20 | 4.75 | 2.51 | -1.97 | 4,235 |
| 20261226/17 | 22 | 9 | 6.53 | 12.85 | 19.38 | 15.49 | -0.98 | 4,148 |
| 20261226/18 | 19 | 23 | 6.86 | -6.85 | 0.01 | -3.70 | -1.55 | 4,204 |
| 20261226/19 | 20 | 27 | 6.36 | -2.32 | 4.03 | 0.47 | -0.39 | 4,203 |
| 20261226/20 | 18 | 8 | 2.85 | 2.92 | 5.76 | 3.86 | +1.63 | 4,266 |
| 20261226/23 | 24 | 2 | 2.83 | 18.59 | 21.42 | 19.77 | +2.00 | 4,277 |
| 20261227/00 | 20 | 1 | 4.79 | 3.49 | 8.28 | 4.93 | -0.50 | 4,244 |
| 20261227/01 | 16 | 0 | 4.07 | 1.58 | 5.66 | 2.51 | +nan | 4,246 |
| 20261227/02 | 18 | 1 | 1.63 | -2.27 | -0.64 | -1.66 | -0.75 | 4,255 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.72 | -235.34 | -146.63 |
| Will Trump veto the chip export bill? | 28.03 | -101.63 | -73.60 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.70 | -68.87 | -67.17 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.15 | -78.28 | -56.13 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.10 | -72.04 | -55.94 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 13.20 | -62.00 | -48.80 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will Paul vs. Doumbe go the distance? | 9.62 | 40.49 | 50.10 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.34 | 20.12 | 50.45 |
| Will the highest temperature in London be 9°C on December 21? | 7.06 | 46.83 | 53.89 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.96 | 71.33 | 75.29 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.86 | 61.05 | 82.91 |
| Will Doumbe win by KO/TKO/DQ? | 13.94 | 86.54 | 100.47 |