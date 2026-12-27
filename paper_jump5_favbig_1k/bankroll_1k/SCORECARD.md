# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 175 (151.1 h of data).
- **Reward:** $652.53 (pessimistic $284.09, optimistic $904.89).
- **Fill PnL** (marked to mid): $-349.48 on 1,709 fills, $30,458 traded.
- **Net:** $303.05, pessimistic $-65.39. That is about $48 per day (pessimistic $-10).
- **Hours with a positive net:** 109 of 175.

- **Open inventory now:** $213.68 across 24 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $295.00, pessimistic $-73.44. Inventory at liquidation $205.63 against $213.68 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +30.30% (pessimistic -6.54%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 25 markets with about $2,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $105.82 (pessimistic $48.78, optimistic $128.23).
- **Fill PnL** (marked to mid): $-28.94 on 411 fills, $6,563 traded.
- **Net:** $76.88, pessimistic $19.85. That is about $87 per day (pessimistic $23).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/00 | 17 | 22 | 3.80 | -4.59 | -0.79 | -2.82 | -1.81 | 563 |
| 20261226/01 | 17 | 31 | 5.71 | 4.54 | 10.24 | 7.67 | +0.11 | 414 |
| 20261226/02 | 16 | 30 | 7.15 | -1.70 | 5.46 | 1.70 | +0.43 | 497 |
| 20261226/03 | 17 | 27 | 5.24 | 3.50 | 8.74 | 5.68 | -0.24 | 463 |
| 20261226/04 | 20 | 1 | 0.78 | 1.06 | 1.84 | 1.37 | +2.50 | 447 |
| 20261226/04 | 21 | 17 | 3.42 | -15.73 | -12.31 | -14.28 | -1.50 | 342 |
| 20261226/05 | 22 | 10 | 4.81 | 1.52 | 6.34 | 3.61 | -0.25 | 318 |
| 20261226/06 | 22 | 8 | 3.76 | 4.24 | 8.00 | 5.80 | +0.52 | 383 |
| 20261226/07 | 20 | 34 | 5.03 | -1.56 | 3.46 | 0.48 | -1.22 | 478 |
| 20261226/08 | 21 | 11 | 2.39 | -2.70 | -0.31 | -1.74 | -2.48 | 387 |
| 20261226/09 | 19 | 6 | 1.63 | 4.16 | 5.80 | 4.78 | -0.58 | 518 |
| 20261226/09 | 18 | 4 | 0.88 | 1.68 | 2.56 | 2.00 | +0.42 | 378 |
| 20261226/10 | 19 | 5 | 3.80 | -5.59 | -1.79 | -3.95 | -1.29 | 280 |
| 20261226/11 | 21 | 7 | 2.66 | 4.14 | 6.80 | 5.15 | -0.65 | 308 |
| 20261226/12 | 21 | 8 | 2.94 | -44.24 | -41.30 | -43.12 | -7.31 | 409 |
| 20261226/13 | 20 | 15 | 2.94 | 11.66 | 14.60 | 12.94 | -2.02 | 307 |
| 20261226/14 | 19 | 20 | 4.40 | 4.49 | 8.89 | 6.68 | +0.25 | 355 |
| 20261226/15 | 20 | 0 | 0.84 | -1.60 | -0.76 | -1.29 | +nan | 353 |
| 20261226/15 | 18 | 9 | 3.15 | -0.96 | 2.19 | 0.31 | -1.42 | 362 |
| 20261226/16 | 21 | 15 | 2.29 | 7.23 | 9.52 | 8.25 | -1.57 | 498 |
| 20261226/17 | 22 | 26 | 3.99 | 8.23 | 12.22 | 10.01 | -0.37 | 541 |
| 20261226/18 | 21 | 20 | 2.21 | -6.00 | -3.78 | -5.02 | +0.04 | 581 |
| 20261226/19 | 21 | 27 | 2.97 | 5.08 | 8.05 | 6.36 | -0.33 | 339 |
| 20261226/20 | 22 | 2 | 1.12 | 0.69 | 1.82 | 1.15 | +0.25 | 383 |
| 20261226/23 | 24 | 2 | 0.87 | 4.95 | 5.83 | 5.29 | +0.00 | 464 |
| 20261227/00 | 24 | 2 | 0.98 | 2.60 | 3.58 | 2.95 | +1.27 | 425 |
| 20261227/01 | 23 | 3 | 1.92 | 1.14 | 3.06 | 1.59 | -0.05 | 401 |
| 20261227/02 | 24 | 3 | 2.05 | 3.48 | 5.53 | 4.22 | -1.02 | 326 |
| 20261227/03 | 23 | 5 | 2.45 | 2.66 | 5.11 | 3.35 | +0.68 | 396 |
| 20261227/04 | 22 | 0 | 1.31 | 2.07 | 3.38 | 2.57 | +nan | 398 |
| 20261227/04 | 22 | 0 | 0.69 | -0.85 | -0.16 | -0.61 | +nan | 397 |
| 20261227/05 | 22 | 3 | 2.32 | 3.71 | 6.04 | 4.63 | -1.48 | 379 |
| 20261227/06 | 23 | 0 | 0.78 | -5.83 | -5.05 | -5.52 | +nan | 373 |
| 20261227/07 | 23 | 1 | 2.12 | 0.94 | 3.06 | 1.99 | +2.00 | 400 |
| 20261227/08 | 23 | 2 | 2.93 | 0.56 | 3.49 | 1.93 | -1.00 | 412 |
| 20261227/09 | 21 | 10 | 2.37 | -0.53 | 1.84 | 0.62 | -2.56 | 417 |
| 20261227/09 | 21 | 0 | 0.07 | 0.00 | 0.07 | 0.03 | +nan | 417 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 417 |
| 20261227/10 | 20 | 34 | 3.24 | 1.39 | 4.63 | 2.92 | -0.90 | 315 |
| 20261227/11 | 21 | 36 | 3.57 | 17.64 | 21.21 | 19.19 | -0.30 | 306 |
| 20261227/12 | 22 | 28 | 8.72 | -4.04 | 4.68 | -0.43 | +0.10 | 445 |
| 20261227/13 | 24 | 60 | 5.60 | 4.01 | 9.61 | 6.03 | -0.09 | 286 |
| 20261227/14 | 24 | 30 | 13.00 | 17.23 | 30.23 | 23.86 | -0.12 | 472 |
| 20261227/15 | 23 | 42 | 3.77 | -0.07 | 3.69 | 1.41 | -0.82 | 269 |
| 20261227/15 | 24 | 20 | 5.46 | -6.94 | -1.48 | -4.61 | +1.59 | 311 |
| 20261227/16 | 24 | 37 | 17.82 | -0.34 | 17.48 | 9.75 | +0.64 | 301 |
| 20261227/17 | 25 | 41 | 14.37 | 17.02 | 31.39 | 24.53 | -1.16 | 294 |
| 20261227/18 | 25 | 52 | 9.39 | -89.72 | -80.33 | -85.87 | +0.93 | 214 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| McEntee's Republican nomination odds hit 12% by March 31? | 3.48 | -31.00 | -27.52 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.65 | -28.28 | -24.64 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 26.89 | -47.42 | -20.52 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.48 | -23.50 | -20.02 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.76 | -28.65 | -17.89 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 3.20 | -20.66 | -17.46 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.36 | -28.59 | -16.23 |
| US strike on Cuba by December 31? | 6.63 | -21.74 | -15.11 |
| US x Cuba military clash in 2026? | 9.19 | 17.37 | 26.56 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 40.25 | -8.86 | 31.39 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 12.71 | 26.08 | 38.79 |
| O/U 7.5 Rounds | 27.52 | 17.40 | 44.92 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.11 | 29.32 | 50.42 |
| Will Trump veto the chip export bill? | 32.18 | 32.96 | 65.14 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 30.46 | 36.79 | 67.24 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |