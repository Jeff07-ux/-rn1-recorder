# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 293 (252.2 h of data).
- **Reward:** $1,318.24 (pessimistic $531.91, optimistic $1,852.78).
- **Fill PnL** (marked to mid): $-681.42 on 3,404 fills, $68,869 traded.
- **Net:** $636.82, pessimistic $-149.51. That is about $61 per day (pessimistic $-14).
- **Hours with a positive net:** 178 of 293.

- **Open inventory now:** $329.44 across 25 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $628.25, pessimistic $-158.08. Inventory at liquidation $320.87 against $329.44 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +63.68% (pessimistic -14.95%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 26 markets with about $2,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.7 h of data).
- **Reward:** $221.20 (pessimistic $82.01, optimistic $307.35).
- **Fill PnL** (marked to mid): $-101.82 on 705 fills, $14,972 traded.
- **Net:** $119.37, pessimistic $-19.81. That is about $145 per day (pessimistic $-24).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/15 | 24 | 3 | 0.35 | -4.56 | -4.21 | -4.43 | +0.26 | 394 |
| 20261230/16 | 25 | 2 | 4.40 | -8.46 | -4.06 | -6.62 | -0.09 | 304 |
| 20261230/17 | 25 | 17 | 5.31 | -0.01 | 5.29 | 2.26 | +0.33 | 339 |
| 20261230/18 | 24 | 6 | 5.74 | -0.59 | 5.15 | 2.00 | +0.04 | 299 |
| 20261230/19 | 25 | 6 | 3.63 | -2.13 | 1.50 | -0.65 | -1.15 | 319 |
| 20261230/20 | 25 | 12 | 3.64 | -23.49 | -19.84 | -22.08 | -2.69 | 366 |
| 20261230/21 | 25 | 2 | 1.43 | 5.25 | 6.69 | 5.88 | -0.67 | 361 |
| 20261231/00 | 21 | 42 | 3.48 | -9.06 | -5.58 | -7.78 | +0.42 | 377 |
| 20261231/01 | 23 | 13 | 4.22 | -9.13 | -4.91 | -7.59 | -0.76 | 232 |
| 20261231/02 | 25 | 9 | 5.97 | -2.13 | 3.84 | 0.46 | +0.22 | 285 |
| 20261231/03 | 24 | 12 | 5.09 | 4.57 | 9.67 | 6.67 | +0.54 | 440 |
| 20261231/04 | 25 | 17 | 12.06 | 21.87 | 33.93 | 27.09 | +0.83 | 372 |
| 20261231/05 | 22 | 49 | 16.76 | 3.78 | 20.54 | 12.65 | -0.01 | 436 |
| 20261231/05 | 22 | 25 | 11.07 | -2.91 | 8.16 | 1.95 | +1.05 | 352 |
| 20261231/06 | 22 | 25 | 20.73 | 22.42 | 43.15 | 31.78 | -0.64 | 298 |
| 20261231/07 | 23 | 26 | 12.45 | -17.30 | -4.85 | -12.56 | -0.45 | 434 |
| 20261231/08 | 23 | 20 | 4.59 | 0.35 | 4.94 | 1.98 | -0.35 | 452 |
| 20261231/09 | 23 | 14 | 4.49 | -5.73 | -1.24 | -4.21 | -0.66 | 411 |
| 20261231/10 | 22 | 32 | 4.21 | -21.53 | -17.33 | -20.01 | -0.42 | 364 |
| 20261231/11 | 25 | 16 | 4.56 | -7.05 | -2.50 | -5.46 | -0.89 | 460 |
| 20261231/12 | 24 | 31 | 4.72 | 1.85 | 6.57 | 3.78 | -0.43 | 468 |
| 20261231/13 | 25 | 19 | 4.72 | -1.73 | 2.99 | -0.04 | -0.65 | 326 |
| 20261231/14 | 26 | 5 | 3.64 | 2.09 | 5.73 | 3.35 | -0.96 | 417 |
| 20261231/15 | 26 | 19 | 3.78 | -4.71 | -0.93 | -3.41 | +0.03 | 478 |
| 20261231/16 | 25 | 0 | 1.95 | 2.86 | 4.80 | 3.46 | +nan | 481 |
| 20261231/16 | 28 | 7 | 2.42 | -0.66 | 1.76 | 0.21 | +0.26 | 546 |
| 20261231/17 | 27 | 37 | 5.34 | -0.86 | 4.49 | 1.40 | +0.20 | 549 |
| 20261231/18 | 28 | 27 | 5.79 | -6.28 | -0.49 | -3.24 | +0.18 | 459 |
| 20261231/19 | 26 | 52 | 13.47 | -16.80 | -3.33 | -11.70 | -1.08 | 510 |
| 20261231/20 | 24 | 37 | 12.01 | -40.41 | -28.40 | -36.01 | +0.48 | 436 |
| 20261231/21 | 24 | 32 | 11.04 | -1.59 | 9.45 | 2.77 | -0.30 | 458 |
| 20261231/21 | 23 | 15 | 1.47 | -13.25 | -11.78 | -12.71 | -1.74 | 575 |
| 20261231/22 | 23 | 92 | 10.05 | 38.98 | 49.02 | 42.59 | +1.08 | 447 |
| 20261231/23 | 25 | 96 | 30.66 | -3.66 | 27.00 | 7.69 | +0.41 | 433 |
| 20270101/00 | 26 | 44 | 14.40 | -41.11 | -26.71 | -35.88 | -0.77 | 385 |
| 20270101/01 | 27 | 22 | 16.52 | 17.02 | 33.54 | 23.18 | -0.33 | 462 |
| 20270101/02 | 26 | 47 | 15.44 | -24.29 | -8.85 | -18.74 | -0.89 | 429 |
| 20270101/03 | 26 | 7 | 4.20 | -9.04 | -4.83 | -7.51 | -2.50 | 481 |
| 20270101/09 | 24 | 7 | 1.15 | -26.76 | -25.61 | -26.36 | -0.55 | 447 |
| 20270101/10 | 24 | 39 | 9.12 | 4.35 | 13.47 | 7.55 | +0.07 | 305 |
| 20270101/11 | 25 | 12 | 6.43 | -0.04 | 6.39 | 1.87 | +0.09 | 436 |
| 20270101/12 | 26 | 13 | 4.67 | 6.70 | 11.38 | 8.40 | +0.47 | 386 |
| 20270101/13 | 27 | 13 | 6.60 | -9.86 | -3.25 | -7.62 | +0.00 | 389 |
| 20270101/14 | 27 | 15 | 9.10 | -0.29 | 8.81 | 2.90 | +0.74 | 364 |
| 20270101/15 | 26 | 6 | 3.05 | 4.16 | 7.22 | 5.27 | -0.21 | 402 |
| 20270101/15 | 26 | 17 | 7.99 | 14.70 | 22.69 | 17.55 | -0.16 | 415 |
| 20270101/16 | 26 | 36 | 15.84 | 10.74 | 26.58 | 16.72 | -0.12 | 398 |
| 20270101/17 | 26 | 32 | 12.45 | -6.44 | 6.02 | -1.63 | +0.11 | 329 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -35.88 | -34.65 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| Next Grok Model (4.8+) released by January 7, 2027? | 8.27 | -32.67 | -24.40 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.93 | -28.28 | -24.35 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.42 | -23.50 | -20.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.56 | -20.00 | -19.44 |
| US x Iran effective ceasefire continues through January 8, 2027? | 11.17 | -29.13 | -17.97 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 27.59 | 6.73 | 34.33 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 13.26 | 34.07 | 47.34 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 35.16 | 13.36 | 48.52 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.53 | 36.83 | 56.36 |
| Israel x Iran ceasefire continues through January 2, 2027? | 46.08 | 18.75 | 64.83 |
| Will 4 Jensen Huang affairs be reported by December 31? | 28.35 | 37.97 | 66.32 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |