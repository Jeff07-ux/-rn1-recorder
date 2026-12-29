# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 219 (188.6 h of data).
- **Reward:** $928.63 (pessimistic $388.57, optimistic $1,304.32).
- **Fill PnL** (marked to mid): $-431.15 on 2,335 fills, $44,073 traded.
- **Net:** $497.47, pessimistic $-42.58. That is about $63 per day (pessimistic $-5).
- **Hours with a positive net:** 137 of 219.

- **Open inventory now:** $393.78 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $485.93, pessimistic $-54.12. Inventory at liquidation $382.24 against $393.78 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +49.75% (pessimistic -4.26%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 25 markets with about $2,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $127.62 (pessimistic $50.26, optimistic $178.28).
- **Fill PnL** (marked to mid): $-13.51 on 303 fills, $5,524 traded.
- **Net:** $114.11, pessimistic $36.75. That is about $133 per day (pessimistic $43).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/11 | 20 | 40 | 3.91 | 31.10 | 35.01 | 32.73 | +0.80 | 442 |
| 20261227/12 | 20 | 46 | 7.69 | 0.45 | 8.14 | 4.46 | -0.14 | 493 |
| 20261227/13 | 22 | 42 | 6.01 | -6.30 | -0.28 | -4.31 | +0.24 | 380 |
| 20261227/14 | 24 | 46 | 5.38 | 15.90 | 21.28 | 18.11 | +0.28 | 347 |
| 20261227/15 | 24 | 14 | 2.06 | -5.25 | -3.19 | -4.49 | +0.38 | 427 |
| 20261227/15 | 23 | 17 | 4.29 | -17.51 | -13.22 | -15.89 | +0.04 | 390 |
| 20261227/16 | 24 | 13 | 6.99 | -13.12 | -6.13 | -9.31 | +0.91 | 428 |
| 20261227/17 | 24 | 33 | 7.41 | 6.32 | 13.74 | 9.09 | -0.71 | 316 |
| 20261227/18 | 24 | 36 | 9.14 | -31.76 | -22.62 | -28.23 | +1.36 | 377 |
| 20261227/19 | 23 | 24 | 6.66 | -2.64 | 4.02 | -0.95 | -1.14 | 413 |
| 20261227/20 | 23 | 11 | 2.10 | 5.84 | 7.94 | 6.62 | -2.50 | 425 |
| 20261227/20 | 22 | 2 | 0.66 | 1.91 | 2.57 | 2.17 | +0.79 | 439 |
| 20261227/21 | 24 | 5 | 4.02 | 10.42 | 14.44 | 11.83 | +1.09 | 364 |
| 20261227/22 | 23 | 4 | 2.73 | -0.43 | 2.30 | 0.40 | +0.19 | 381 |
| 20261227/23 | 23 | 16 | 1.87 | 11.27 | 13.14 | 11.94 | -0.86 | 413 |
| 20261228/00 | 22 | 29 | 3.03 | -22.87 | -19.84 | -21.80 | -0.95 | 311 |
| 20261228/01 | 21 | 10 | 3.90 | 16.10 | 20.00 | 17.62 | +1.19 | 322 |
| 20261228/02 | 21 | 2 | 0.63 | -0.01 | 0.62 | 0.24 | -1.50 | 317 |
| 20261228/08 | 18 | 27 | 5.26 | -0.12 | 5.14 | 1.64 | -1.31 | 332 |
| 20261228/09 | 18 | 16 | 4.34 | -0.58 | 3.76 | 1.11 | -0.08 | 393 |
| 20261228/10 | 20 | 20 | 6.20 | 16.26 | 22.46 | 18.72 | +0.43 | 483 |
| 20261228/11 | 21 | 17 | 13.55 | 0.39 | 13.94 | 5.36 | -0.17 | 478 |
| 20261228/12 | 21 | 30 | 11.45 | 21.31 | 32.76 | 26.12 | -0.24 | 448 |
| 20261228/13 | 21 | 19 | 2.70 | 3.22 | 5.93 | 4.44 | +0.09 | 376 |
| 20261228/13 | 23 | 4 | 1.22 | 17.12 | 18.34 | 17.78 | -1.49 | 476 |
| 20261228/14 | 22 | 28 | 2.49 | 15.40 | 17.89 | 16.48 | -2.13 | 454 |
| 20261228/15 | 23 | 33 | 2.65 | 13.58 | 16.22 | 14.59 | -1.35 | 480 |
| 20261228/16 | 25 | 23 | 3.61 | -16.36 | -12.75 | -14.92 | -1.42 | 442 |
| 20261228/17 | 25 | 14 | 6.37 | -8.82 | -2.45 | -6.39 | -3.38 | 433 |
| 20261228/18 | 27 | 12 | 11.34 | -14.75 | -3.41 | -10.52 | -2.34 | 434 |
| 20261228/19 | 23 | 0 | 0.75 | 2.46 | 3.21 | 2.74 | +nan | 437 |
| 20261228/19 | 25 | 18 | 10.09 | 2.11 | 12.21 | 6.70 | -2.54 | 485 |
| 20261228/20 | 23 | 21 | 6.33 | -5.11 | 1.21 | -2.45 | -1.34 | 549 |
| 20261228/21 | 25 | 14 | 7.84 | -10.03 | -2.19 | -6.83 | -1.74 | 399 |
| 20261228/22 | 23 | 12 | 6.92 | 1.89 | 8.81 | 4.12 | +0.56 | 470 |
| 20261228/23 | 21 | 24 | 6.75 | 10.63 | 17.38 | 13.56 | -5.33 | 444 |
| 20261229/00 | 21 | 11 | 2.76 | 0.37 | 3.13 | 1.32 | +0.05 | 609 |
| 20261229/00 | 20 | 2 | 1.73 | -1.87 | -0.14 | -1.24 | -1.28 | 601 |
| 20261229/01 | 19 | 6 | 2.32 | -9.11 | -6.79 | -8.28 | -0.45 | 392 |
| 20261229/02 | 21 | 16 | 2.79 | 4.77 | 7.56 | 5.85 | +0.01 | 373 |
| 20261229/03 | 20 | 2 | 2.28 | 4.20 | 6.49 | 5.12 | +1.05 | 436 |
| 20261229/04 | 23 | 35 | 24.33 | -5.70 | 18.64 | 4.44 | -0.29 | 557 |
| 20261229/05 | 23 | 5 | 9.43 | -6.66 | 2.78 | -2.99 | +0.04 | 538 |
| 20261229/05 | 24 | 0 | 0.19 | 0.09 | 0.29 | 0.18 | +nan | 539 |
| 20261229/06 | 23 | 3 | 1.69 | -3.40 | -1.71 | -2.83 | +0.03 | 511 |
| 20261229/07 | 23 | 13 | 7.26 | 5.75 | 13.02 | 8.14 | +0.29 | 401 |
| 20261229/08 | 24 | 2 | 4.37 | -5.65 | -1.28 | -4.08 | -1.70 | 416 |
| 20261229/09 | 25 | 5 | 2.10 | -4.44 | -2.33 | -3.74 | +0.79 | 394 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Doumbe win by KO/TKO/DQ? | 13.49 | -53.39 | -39.90 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.37 | -39.79 | -33.42 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 22.89 | -47.57 | -24.69 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.80 | -23.50 | -20.70 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.97 | -23.94 | -19.98 |
| Will Trump veto the chip export bill? | 14.77 | -32.34 | -17.57 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 22.23 | -38.24 | -16.01 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.62 | -26.89 | -14.27 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 15.42 | 18.78 | 34.20 |
| Israel x Iran ceasefire continues through January 31, 2027? | 2.00 | 33.54 | 35.54 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 36.23 | 1.17 | 37.41 |
| Will Jake Paul win by decision? | 6.67 | 35.69 | 42.37 |
| O/U 7.5 Rounds | 27.83 | 17.40 | 45.23 |
| Will 4 Jensen Huang affairs be reported by December 31? | 24.91 | 30.48 | 55.39 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.46 | 44.16 | 63.61 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |