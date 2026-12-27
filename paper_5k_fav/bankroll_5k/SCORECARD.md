# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 157 (135.9 h of data).
- **Reward:** $1,394.73 (pessimistic $617.39, optimistic $1,883.29).
- **Fill PnL** (marked to mid): $-735.09 on 3,104 fills, $48,255 traded.
- **Net:** $659.64, pessimistic $-117.70. That is about $116 per day (pessimistic $-21).
- **Hours with a positive net:** 95 of 157.

- **Open inventory now:** $4,340.25 across 159 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $347.27, pessimistic $-430.07. Inventory at liquidation $4,027.88 against $4,340.25 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +13.19% (pessimistic -2.35%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.4 h of data).
- **Reward:** $96.45 (pessimistic $39.64, optimistic $130.93).
- **Fill PnL** (marked to mid): $-41.06 on 260 fills, $4,195 traded.
- **Net:** $55.39, pessimistic $-1.43. That is about $62 per day (pessimistic $-2).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/04 | 20 | 8 | 5.39 | -15.10 | -9.71 | -13.11 | +0.19 | 4,193 |
| 20261225/05 | 24 | 8 | 7.38 | -9.23 | -1.84 | -6.33 | -3.11 | 4,341 |
| 20261225/06 | 25 | 15 | 8.39 | 17.86 | 26.26 | 21.08 | -0.05 | 4,357 |
| 20261225/07 | 25 | 11 | 5.48 | 5.46 | 10.94 | 7.51 | -0.71 | 4,290 |
| 20261225/08 | 21 | 10 | 5.52 | -7.69 | -2.17 | -5.51 | +0.67 | 4,313 |
| 20261225/08 | 20 | 6 | 1.91 | 0.17 | 2.08 | 0.98 | +1.02 | 4,394 |
| 20261225/09 | 20 | 17 | 6.16 | -7.92 | -1.76 | -5.59 | -0.49 | 4,367 |
| 20261225/10 | 23 | 8 | 5.53 | -0.46 | 5.07 | 2.07 | -2.03 | 4,310 |
| 20261225/11 | 25 | 10 | 8.13 | -8.19 | -0.07 | -4.00 | -0.88 | 4,347 |
| 20261225/12 | 21 | 12 | 5.37 | 0.07 | 5.44 | 2.39 | -4.18 | 4,338 |
| 20261225/13 | 22 | 3 | 5.35 | 0.84 | 6.19 | 3.06 | -1.00 | 4,310 |
| 20261225/17 | 13 | 0 | 2.50 | 15.86 | 18.36 | 16.84 | +nan | 4,326 |
| 20261225/18 | 17 | 7 | 5.40 | -2.62 | 2.78 | -0.52 | -8.44 | 4,331 |
| 20261225/19 | 17 | 3 | 3.60 | 6.72 | 10.32 | 8.30 | -0.84 | 4,324 |
| 20261225/20 | 20 | 10 | 2.90 | -9.41 | -6.51 | -8.31 | -0.45 | 4,226 |
| 20261225/21 | 17 | 5 | 3.95 | -11.35 | -7.40 | -9.71 | -4.57 | 4,182 |
| 20261225/22 | 21 | 12 | 5.93 | 1.73 | 7.66 | 4.64 | -3.00 | 4,308 |
| 20261225/22 | 16 | 0 | 0.51 | 1.82 | 2.33 | 2.04 | +nan | 4,310 |
| 20261225/23 | 22 | 13 | 4.41 | 20.17 | 24.58 | 22.00 | -0.38 | 4,219 |
| 20261226/00 | 20 | 15 | 3.77 | 5.71 | 9.48 | 7.56 | -1.30 | 4,327 |
| 20261226/01 | 22 | 7 | 6.53 | -2.43 | 4.10 | 1.08 | -1.34 | 4,399 |
| 20261226/02 | 21 | 19 | 4.97 | -4.06 | 0.91 | -1.78 | +0.74 | 4,548 |
| 20261226/03 | 21 | 13 | 4.14 | -9.83 | -5.70 | -8.03 | -0.76 | 4,428 |
| 20261226/04 | 20 | 3 | 1.49 | -2.08 | -0.59 | -1.51 | +0.10 | 4,383 |
| 20261226/04 | 21 | 14 | 3.40 | -9.16 | -5.76 | -7.65 | -0.97 | 4,379 |
| 20261226/05 | 19 | 17 | 5.43 | 1.83 | 7.25 | 4.05 | -0.47 | 4,300 |
| 20261226/06 | 21 | 11 | 4.56 | 1.11 | 5.67 | 2.99 | +0.88 | 4,445 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 88.53 | -233.02 | -144.50 |
| Will the highest temperature in Miami be between 76°F and 77°F on December 21? | 1.70 | -68.87 | -67.17 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 22.15 | -78.28 | -56.13 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 16.10 | -72.04 | -55.94 |
| Will Trump veto the chip export bill? | 27.61 | -81.59 | -53.98 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 13.20 | -62.00 | -48.80 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will Paul vs. Doumbe go the distance? | 9.62 | 40.49 | 50.10 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 30.34 | 20.12 | 50.45 |
| Will the highest temperature in London be 9°C on December 21? | 7.06 | 46.83 | 53.89 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.94 | 44.37 | 64.31 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 3.96 | 71.33 | 75.29 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |
| Will Doumbe win by KO/TKO/DQ? | 13.94 | 86.54 | 100.47 |