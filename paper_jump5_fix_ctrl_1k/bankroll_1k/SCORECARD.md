# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 231 (199.1 h of data).
- **Reward:** $960.42 (pessimistic $400.56, optimistic $1,352.21).
- **Fill PnL** (marked to mid): $-471.20 on 2,411 fills, $45,848 traded.
- **Net:** $489.22, pessimistic $-70.64. That is about $59 per day (pessimistic $-9).
- **Hours with a positive net:** 144 of 231.

- **Open inventory now:** $336.67 across 18 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $479.00, pessimistic $-80.86. Inventory at liquidation $326.45 against $336.67 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +48.92% (pessimistic -7.06%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $93.06 (pessimistic $35.49, optimistic $138.04).
- **Fill PnL** (marked to mid): $-61.67 on 176 fills, $4,176 traded.
- **Net:** $31.38, pessimistic $-26.18. That is about $37 per day (pessimistic $-31).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261229/10 | 26 | 1 | 3.49 | -4.02 | -0.53 | -2.74 | +0.50 | 434 |
| 20261229/11 | 25 | 2 | 1.04 | -3.71 | -2.67 | -3.33 | -0.92 | 441 |
| 20261229/18 | 17 | 13 | 1.19 | 0.30 | 1.49 | 0.70 | +0.73 | 417 |
| 20261229/19 | 21 | 2 | 2.17 | -2.00 | 0.17 | -1.20 | +0.25 | 298 |
| 20261229/20 | 24 | 8 | 4.27 | -2.93 | 1.34 | -1.33 | -0.51 | 215 |
| 20261229/21 | 24 | 6 | 2.79 | -4.35 | -1.57 | -3.26 | -1.67 | 235 |
| 20261229/22 | 22 | 6 | 3.94 | 1.50 | 5.45 | 3.01 | +0.17 | 253 |
| 20261229/23 | 24 | 4 | 1.77 | -1.13 | 0.64 | -0.42 | +0.13 | 348 |
| 20261229/23 | 23 | 2 | 1.33 | 0.64 | 1.97 | 1.11 | +0.75 | 316 |
| 20261230/00 | 22 | 3 | 3.30 | -16.65 | -13.35 | -15.25 | -2.98 | 311 |
| 20261230/01 | 22 | 19 | 4.10 | -14.14 | -10.05 | -12.63 | -0.71 | 484 |
| 20261230/02 | 21 | 10 | 2.41 | 6.45 | 8.86 | 7.27 | -0.63 | 337 |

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
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 36.24 | 1.17 | 37.42 |
| Israel x Iran ceasefire continues through January 31, 2027? | 2.47 | 37.55 | 40.02 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 17.49 | 23.92 | 41.41 |
| Will Jake Paul win by decision? | 6.67 | 35.69 | 42.37 |
| O/U 7.5 Rounds | 27.83 | 17.40 | 45.23 |
| Will 4 Jensen Huang affairs be reported by December 31? | 26.34 | 28.74 | 55.08 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.46 | 44.16 | 63.61 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |