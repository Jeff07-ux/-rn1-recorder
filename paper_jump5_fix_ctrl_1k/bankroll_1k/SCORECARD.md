# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 180 (155.2 h of data).
- **Reward:** $731.91 (pessimistic $312.93, optimistic $1,031.45).
- **Fill PnL** (marked to mid): $-477.72 on 1,800 fills, $33,688 traded.
- **Net:** $254.18, pessimistic $-164.79. That is about $39 per day (pessimistic $-25).
- **Hours with a positive net:** 108 of 180.

- **Open inventory now:** $377.12 across 24 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $240.79, pessimistic $-178.18. Inventory at liquidation $363.73 against $377.12 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +25.42% (pessimistic -16.48%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 24 markets with about $2,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $84.39 (pessimistic $34.80, optimistic $105.74).
- **Fill PnL** (marked to mid): $-36.57 on 390 fills, $6,675 traded.
- **Net:** $47.82, pessimistic $-1.77. That is about $54 per day (pessimistic $-2).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/00 | 18 | 9 | 4.81 | -8.06 | -3.25 | -5.65 | -2.53 | 429 |
| 20261226/01 | 15 | 44 | 7.34 | -2.17 | 5.18 | 1.55 | -0.09 | 501 |
| 20261226/02 | 16 | 32 | 10.29 | -5.52 | 4.77 | -0.42 | +0.13 | 455 |
| 20261226/03 | 17 | 32 | 6.74 | -4.01 | 2.73 | -1.26 | -1.06 | 391 |
| 20261226/04 | 19 | 2 | 1.60 | -2.07 | -0.48 | -1.42 | -0.26 | 408 |
| 20261226/04 | 18 | 15 | 3.62 | -3.33 | 0.29 | -1.85 | -0.65 | 477 |
| 20261226/05 | 20 | 16 | 4.47 | 4.98 | 9.45 | 6.77 | +0.18 | 352 |
| 20261226/06 | 21 | 13 | 4.53 | 1.34 | 5.88 | 3.20 | -0.21 | 436 |
| 20261226/07 | 19 | 28 | 6.37 | -0.42 | 5.95 | 2.13 | -0.71 | 471 |
| 20261226/08 | 19 | 19 | 2.89 | -7.19 | -4.30 | -6.00 | -1.04 | 372 |
| 20261226/09 | 19 | 16 | 3.69 | 8.76 | 12.45 | 10.20 | +0.11 | 429 |
| 20261226/09 | 19 | 6 | 0.71 | 9.66 | 10.36 | 9.90 | +0.73 | 507 |
| 20261226/10 | 16 | 17 | 1.51 | -14.91 | -13.40 | -14.31 | -1.56 | 366 |
| 20261226/11 | 21 | 6 | 2.90 | 6.25 | 9.15 | 7.34 | +0.49 | 327 |
| 20261226/12 | 21 | 7 | 2.35 | -7.94 | -5.60 | -7.10 | +0.75 | 307 |
| 20261226/13 | 21 | 18 | 4.30 | -3.87 | 0.42 | -2.16 | -1.66 | 283 |
| 20261226/14 | 20 | 21 | 4.30 | 2.49 | 6.79 | 4.23 | -0.30 | 284 |
| 20261226/15 | 21 | 0 | 0.92 | 0.48 | 1.40 | 0.80 | +nan | 285 |
| 20261226/15 | 19 | 10 | 4.19 | -5.33 | -1.14 | -3.69 | -1.43 | 428 |
| 20261226/16 | 20 | 11 | 2.41 | 10.41 | 12.83 | 11.37 | -1.42 | 369 |
| 20261226/17 | 22 | 19 | 2.84 | 6.13 | 8.97 | 7.27 | -0.46 | 502 |
| 20261226/18 | 20 | 15 | 2.30 | 0.58 | 2.88 | 1.55 | -0.22 | 452 |
| 20261226/19 | 20 | 37 | 4.21 | 9.74 | 13.94 | 11.94 | -0.39 | 389 |
| 20261226/20 | 21 | 2 | 1.26 | -0.50 | 0.75 | 0.02 | +0.57 | 466 |
| 20261226/23 | 21 | 9 | 1.19 | -10.09 | -8.91 | -9.64 | +0.10 | 479 |
| 20261227/00 | 22 | 8 | 1.84 | -0.56 | 1.27 | 0.05 | -1.04 | 410 |
| 20261227/01 | 22 | 5 | 2.89 | 5.03 | 7.92 | 5.80 | -0.24 | 410 |
| 20261227/02 | 22 | 4 | 1.61 | 5.45 | 7.06 | 6.04 | +0.86 | 344 |
| 20261227/03 | 20 | 4 | 2.35 | 0.72 | 3.06 | 1.42 | -0.57 | 328 |
| 20261227/04 | 22 | 1 | 1.81 | 1.14 | 2.95 | 1.85 | +0.50 | 320 |
| 20261227/04 | 22 | 1 | 1.20 | 0.19 | 1.39 | 0.78 | +0.50 | 317 |
| 20261227/05 | 20 | 13 | 2.52 | -10.83 | -8.31 | -9.83 | -0.94 | 386 |
| 20261227/06 | 23 | 5 | 1.94 | 4.16 | 6.09 | 4.92 | -0.50 | 408 |
| 20261227/07 | 22 | 5 | 2.10 | 1.19 | 3.28 | 2.07 | +0.15 | 469 |
| 20261227/08 | 22 | 5 | 3.18 | -3.92 | -0.74 | -2.59 | -0.95 | 451 |
| 20261227/09 | 21 | 6 | 4.01 | 0.48 | 4.49 | 2.16 | -0.43 | 369 |
| 20261227/09 | 21 | 0 | 0.10 | -0.03 | 0.07 | 0.02 | +nan | 369 |
| 20261227/10 | 0 | 0 | 0.00 | -0.10 | -0.10 | -0.10 | +nan | 364 |
| 20261227/10 | 21 | 37 | 4.78 | -9.23 | -4.45 | -6.87 | -0.83 | 474 |
| 20261227/11 | 20 | 40 | 3.91 | 31.10 | 35.01 | 32.73 | +0.80 | 442 |
| 20261227/12 | 20 | 46 | 7.69 | 0.45 | 8.14 | 4.46 | -0.14 | 493 |
| 20261227/13 | 22 | 42 | 6.01 | -6.30 | -0.28 | -4.31 | +0.24 | 380 |
| 20261227/14 | 24 | 46 | 5.38 | 15.90 | 21.28 | 18.11 | +0.28 | 347 |
| 20261227/15 | 24 | 14 | 2.06 | -5.25 | -3.19 | -4.49 | +0.38 | 427 |
| 20261227/15 | 23 | 17 | 4.29 | -17.51 | -13.22 | -15.89 | +0.04 | 390 |
| 20261227/16 | 24 | 13 | 6.99 | -13.12 | -6.13 | -9.31 | +0.91 | 428 |
| 20261227/17 | 24 | 33 | 7.41 | 6.32 | 13.74 | 9.09 | -0.71 | 316 |
| 20261227/18 | 24 | 36 | 9.14 | -31.76 | -22.62 | -28.23 | +1.36 | 377 |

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
| Will Bogoljub Karić win the second-most votes in the first round of the 2026 Ser | 5.37 | 13.93 | 19.30 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 48.60 | -20.18 | 28.42 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 34.66 | 1.61 | 36.27 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 14.09 | 24.80 | 38.88 |
| Will Jake Paul win by decision? | 6.67 | 35.69 | 42.37 |
| O/U 7.5 Rounds | 27.83 | 17.40 | 45.23 |
| Will 4 Jensen Huang affairs be reported by December 31? | 22.44 | 48.25 | 70.70 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |