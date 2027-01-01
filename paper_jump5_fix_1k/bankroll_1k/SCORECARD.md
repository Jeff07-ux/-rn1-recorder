# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 288 (248.8 h of data).
- **Reward:** $1,327.87 (pessimistic $550.87, optimistic $1,828.06).
- **Fill PnL** (marked to mid): $-774.12 on 3,126 fills, $62,205 traded.
- **Net:** $553.75, pessimistic $-223.25. That is about $53 per day (pessimistic $-22).
- **Hours with a positive net:** 172 of 288.

- **Open inventory now:** $344.27 across 24 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $539.63, pessimistic $-237.37. Inventory at liquidation $330.15 against $344.27 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +55.37% (pessimistic -22.32%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 25 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $225.98 (pessimistic $95.46, optimistic $305.27).
- **Fill PnL** (marked to mid): $-111.38 on 554 fills, $12,379 traded.
- **Net:** $114.60, pessimistic $-15.92. That is about $130 per day (pessimistic $-18).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/04 | 22 | 0 | 0.17 | 0.00 | 0.17 | 0.07 | +nan | 320 |
| 20261230/05 | 22 | 7 | 4.53 | -5.43 | -0.90 | -3.72 | -1.67 | 327 |
| 20261230/06 | 23 | 0 | 3.81 | -1.82 | 1.99 | -0.37 | +nan | 325 |
| 20261230/07 | 23 | 8 | 2.26 | 4.49 | 6.75 | 5.33 | -1.28 | 315 |
| 20261230/08 | 24 | 6 | 4.17 | 3.11 | 7.27 | 4.90 | -0.55 | 218 |
| 20261230/09 | 24 | 2 | 4.17 | -4.35 | -0.19 | -2.73 | -2.00 | 238 |
| 20261230/10 | 24 | 0 | 0.94 | -1.33 | -0.39 | -1.01 | +nan | 236 |
| 20261230/10 | 24 | 4 | 2.15 | -2.06 | 0.09 | -1.21 | +0.03 | 235 |
| 20261230/11 | 25 | 12 | 3.70 | -7.56 | -3.86 | -6.10 | -3.34 | 308 |
| 20261230/12 | 25 | 12 | 3.86 | -1.87 | 1.98 | -0.50 | +0.17 | 385 |
| 20261230/13 | 23 | 5 | 2.13 | -12.77 | -10.63 | -12.04 | -2.86 | 464 |
| 20261230/14 | 23 | 4 | 2.35 | 8.01 | 10.37 | 8.84 | -0.29 | 438 |
| 20261230/15 | 24 | 17 | 3.33 | 9.98 | 13.31 | 11.36 | -0.20 | 524 |
| 20261230/15 | 23 | 0 | 0.20 | -3.23 | -3.03 | -3.16 | +nan | 521 |
| 20261230/16 | 22 | 23 | 4.99 | -23.18 | -18.19 | -20.85 | -1.26 | 473 |
| 20261230/17 | 23 | 25 | 7.10 | -21.21 | -14.11 | -17.84 | -1.59 | 468 |
| 20261230/18 | 21 | 10 | 4.14 | -2.53 | 1.62 | -1.06 | -0.21 | 476 |
| 20261230/19 | 21 | 3 | 4.02 | 1.22 | 5.24 | 2.82 | +2.35 | 519 |
| 20261230/20 | 21 | 6 | 2.92 | -15.64 | -12.72 | -14.58 | -3.14 | 498 |
| 20261230/21 | 21 | 2 | 1.41 | 0.59 | 2.01 | 1.22 | -0.67 | 541 |
| 20261231/00 | 18 | 35 | 1.25 | -2.84 | -1.59 | -2.41 | +1.33 | 539 |
| 20261231/01 | 19 | 6 | 3.54 | -14.39 | -10.85 | -12.90 | -0.16 | 252 |
| 20261231/02 | 22 | 14 | 3.56 | 2.67 | 6.24 | 4.02 | +0.59 | 250 |
| 20261231/03 | 21 | 8 | 6.98 | 9.78 | 16.76 | 11.72 | -0.18 | 342 |
| 20261231/04 | 22 | 16 | 13.77 | 29.18 | 42.96 | 34.66 | -0.03 | 340 |
| 20261231/05 | 19 | 53 | 16.13 | -30.39 | -14.26 | -21.48 | -0.49 | 450 |
| 20261231/05 | 23 | 6 | 7.85 | 0.82 | 8.67 | 3.87 | -3.39 | 478 |
| 20261231/06 | 20 | 22 | 26.48 | 15.18 | 41.66 | 28.09 | -1.05 | 430 |
| 20261231/07 | 18 | 18 | 13.54 | -34.36 | -20.81 | -28.79 | -0.45 | 425 |
| 20261231/08 | 20 | 16 | 3.96 | -0.12 | 3.84 | 1.28 | -0.23 | 506 |
| 20261231/09 | 20 | 37 | 6.68 | -10.28 | -3.59 | -7.89 | -0.36 | 443 |
| 20261231/10 | 19 | 19 | 6.22 | -21.38 | -15.16 | -19.12 | -0.85 | 329 |
| 20261231/11 | 0 | 0 | 0.00 | -0.24 | -0.24 | -0.24 | +nan | 299 |
| 20261231/11 | 25 | 7 | 5.28 | 2.22 | 7.50 | 4.50 | -0.16 | 305 |
| 20261231/12 | 24 | 19 | 3.52 | 5.29 | 8.80 | 6.72 | +0.24 | 222 |
| 20261231/13 | 26 | 11 | 4.69 | 7.51 | 12.20 | 9.18 | -1.88 | 214 |
| 20261231/14 | 26 | 4 | 5.61 | 4.86 | 10.46 | 6.90 | -1.91 | 207 |
| 20261231/15 | 27 | 31 | 5.73 | 10.37 | 16.10 | 12.56 | -0.22 | 444 |
| 20261231/16 | 26 | 14 | 2.41 | -25.49 | -23.08 | -24.48 | -0.83 | 484 |
| 20261231/16 | 29 | 11 | 3.93 | 4.99 | 8.92 | 6.85 | -0.12 | 363 |
| 20261231/17 | 30 | 52 | 8.88 | -6.60 | 2.28 | -1.86 | -0.06 | 497 |
| 20261231/18 | 29 | 20 | 9.36 | 0.91 | 10.27 | 5.69 | -0.68 | 477 |
| 20261231/19 | 25 | 23 | 15.21 | -11.14 | 4.07 | -5.61 | -1.93 | 548 |
| 20261231/20 | 23 | 46 | 12.84 | -38.45 | -25.61 | -33.71 | -1.01 | 345 |
| 20261231/21 | 24 | 34 | 16.00 | -6.66 | 9.34 | -0.27 | -0.30 | 508 |
| 20261231/21 | 23 | 9 | 1.76 | -18.85 | -17.10 | -18.18 | -2.45 | 489 |
| 20261231/22 | 24 | 30 | 13.19 | 1.55 | 14.74 | 6.39 | -0.05 | 411 |
| 20261231/23 | 25 | 56 | 22.93 | 9.73 | 32.65 | 19.01 | +0.68 | 344 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 8, 2027? | 8.55 | -63.77 | -55.22 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.95 | -32.00 | -30.05 |
| Will Doumbe win by KO/TKO/DQ? | 11.95 | -32.71 | -20.76 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.45 | -28.28 | -19.83 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 4.10 | -23.92 | -19.82 |
| Will Trump veto the chip export bill? | 11.25 | -30.74 | -19.49 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.22 | -28.65 | -19.43 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.70 | -20.00 | -19.30 |
| Israel x Iran ceasefire continues through January 1, 2027? | 19.64 | 18.41 | 38.05 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 23.79 | 17.01 | 40.80 |
| Israel x Iran ceasefire continues through January 2, 2027? | 26.97 | 14.17 | 41.13 |
| Will Jake Paul win by decision? | 6.91 | 44.96 | 51.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.49 | 19.07 | 52.57 |
| O/U 7.5 Rounds | 27.01 | 26.71 | 53.72 |
| Israel x Iran ceasefire continues through January 31, 2027? | 12.51 | 43.85 | 56.36 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 51.57 | 9.91 | 61.48 |