# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 295 (254.3 h of data).
- **Reward:** $1,382.73 (pessimistic $571.48, optimistic $1,904.85).
- **Fill PnL** (marked to mid): $-864.48 on 3,244 fills, $65,279 traded.
- **Net:** $518.25, pessimistic $-293.00. That is about $49 per day (pessimistic $-28).
- **Hours with a positive net:** 176 of 295.

- **Open inventory now:** $354.26 across 20 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $510.34, pessimistic $-300.91. Inventory at liquidation $346.35 against $354.26 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +51.82% (pessimistic -29.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $192.41 (pessimistic $76.34, optimistic $263.28).
- **Fill PnL** (marked to mid): $-171.76 on 504 fills, $10,990 traded.
- **Net:** $20.65, pessimistic $-95.42. That is about $24 per day (pessimistic $-111).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20270101/00 | 26 | 46 | 21.65 | -93.10 | -71.44 | -84.42 | -2.65 | 320 |
| 20270101/01 | 27 | 21 | 11.14 | 4.97 | 16.11 | 8.95 | -0.51 | 188 |
| 20270101/02 | 27 | 6 | 5.86 | -11.08 | -5.21 | -8.91 | +0.60 | 221 |
| 20270101/03 | 26 | 3 | 3.07 | 1.85 | 4.92 | 2.98 | -1.00 | 210 |
| 20270101/09 | 21 | 6 | 1.15 | -4.74 | -3.59 | -4.36 | -0.87 | 322 |
| 20270101/10 | 21 | 28 | 7.07 | -4.02 | 3.06 | -1.14 | +0.25 | 412 |
| 20270101/11 | 22 | 8 | 4.92 | 15.75 | 20.67 | 17.15 | -1.14 | 354 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 8, 2027? | 8.55 | -63.77 | -55.22 |
| US x Iran effective ceasefire continues through January 3, 2027? | 1.86 | -34.43 | -32.58 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.95 | -32.00 | -30.05 |
| Will Doumbe win by KO/TKO/DQ? | 11.95 | -32.71 | -20.76 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.45 | -28.28 | -19.83 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 4.10 | -23.92 | -19.82 |
| US x Iran effective ceasefire continues through January 2, 2027? | 5.04 | -24.80 | -19.76 |
| Will Trump veto the chip export bill? | 11.25 | -30.74 | -19.49 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 23.79 | 17.01 | 40.80 |
| Israel x Iran ceasefire continues through January 1, 2027? | 24.57 | 18.02 | 42.58 |
| Israel x Iran ceasefire continues through January 2, 2027? | 34.96 | 14.79 | 49.75 |
| Will Jake Paul win by decision? | 6.91 | 44.96 | 51.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.49 | 19.07 | 52.57 |
| O/U 7.5 Rounds | 27.01 | 26.71 | 53.72 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 51.57 | 9.91 | 61.48 |
| Israel x Iran ceasefire continues through January 31, 2027? | 16.69 | 49.37 | 66.06 |