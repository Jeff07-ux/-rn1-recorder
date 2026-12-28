# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 227 (194.9 h of data).
- **Reward:** $137.00 (pessimistic $51.98, optimistic $215.01).
- **Fill PnL** (marked to mid): $-119.52 on 448 fills, $9,279 traded.
- **Net:** $17.48, pessimistic $-67.55. That is about $2 per day (pessimistic $-8).
- **Hours with a positive net:** 148 of 227.

- **Open inventory now:** $356.34 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-53.77, pessimistic $-138.80. Inventory at liquidation $285.09 against $356.34 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +3.50% (pessimistic -13.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $32.90 (pessimistic $12.43, optimistic $50.66).
- **Fill PnL** (marked to mid): $-67.64 on 124 fills, $2,343 traded.
- **Net:** $-34.74, pessimistic $-55.22. That is about $-41 per day (pessimistic $-65).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/18 | 4 | 6 | 0.19 | -0.91 | -0.72 | -0.85 | -0.86 | 377 |
| 20261226/19 | 4 | 9 | 0.16 | 4.42 | 4.59 | 4.48 | +1.83 | 321 |
| 20261226/20 | 5 | 4 | 0.10 | -0.30 | -0.20 | -0.26 | +0.17 | 465 |
| 20261226/23 | 5 | 0 | 0.03 | 4.64 | 4.66 | 4.65 | +nan | 469 |
| 20261227/00 | 4 | 0 | 0.02 | 1.44 | 1.47 | 1.45 | +nan | 471 |
| 20261227/01 | 4 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 471 |
| 20261227/02 | 4 | 0 | 0.02 | -0.67 | -0.65 | -0.66 | +nan | 470 |
| 20261227/03 | 4 | 0 | 0.06 | -4.11 | -4.05 | -4.09 | +nan | 466 |
| 20261227/04 | 4 | 5 | 0.16 | -3.59 | -3.44 | -3.54 | -0.50 | 441 |
| 20261227/04 | 3 | 0 | 0.05 | 0.94 | 0.99 | 0.95 | +nan | 442 |
| 20261227/05 | 4 | 6 | 0.18 | 8.10 | 8.27 | 8.16 | -0.10 | 366 |
| 20261227/06 | 6 | 2 | 0.45 | 0.18 | 0.63 | 0.32 | +0.95 | 372 |
| 20261227/07 | 6 | 0 | 0.57 | -0.22 | 0.35 | -0.02 | +nan | 372 |
| 20261227/08 | 6 | 0 | 0.24 | -0.02 | 0.22 | 0.06 | +nan | 372 |
| 20261227/09 | 5 | 3 | 0.59 | 0.44 | 1.03 | 0.67 | -0.75 | 372 |
| 20261227/09 | 4 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 372 |
| 20261227/10 | 5 | 1 | 0.32 | 5.74 | 6.06 | 5.85 | +1.00 | 405 |
| 20261227/11 | 4 | 4 | 0.37 | -2.05 | -1.68 | -1.92 | +0.20 | 371 |
| 20261227/12 | 5 | 8 | 0.48 | 3.74 | 4.22 | 3.90 | +0.42 | 428 |
| 20261227/13 | 4 | 7 | 0.27 | 1.68 | 1.95 | 1.76 | +0.84 | 409 |
| 20261227/14 | 5 | 4 | 0.34 | 5.95 | 6.29 | 6.06 | +0.17 | 367 |
| 20261227/15 | 5 | 9 | 0.37 | 2.35 | 2.71 | 2.48 | +0.34 | 405 |
| 20261227/15 | 4 | 3 | 0.61 | -2.99 | -2.37 | -2.78 | -3.62 | 415 |
| 20261227/16 | 5 | 3 | 0.60 | 16.27 | 16.87 | 16.46 | -3.58 | 351 |
| 20261227/17 | 6 | 2 | 0.70 | 4.32 | 5.02 | 4.54 | +1.54 | 356 |
| 20261227/18 | 6 | 17 | 2.21 | -31.65 | -29.44 | -30.87 | +0.09 | 341 |
| 20261227/19 | 5 | 17 | 1.81 | -5.07 | -3.25 | -4.35 | -2.66 | 252 |
| 20261227/20 | 6 | 6 | 1.27 | 2.07 | 3.34 | 2.52 | +0.04 | 268 |
| 20261227/20 | 6 | 1 | 0.21 | -0.96 | -0.74 | -0.88 | +0.50 | 294 |
| 20261227/21 | 6 | 11 | 1.83 | -1.16 | 0.67 | -0.48 | -2.16 | 287 |
| 20261227/22 | 7 | 21 | 1.21 | -8.61 | -7.41 | -8.17 | -0.88 | 331 |
| 20261227/23 | 6 | 8 | 1.74 | 5.43 | 7.17 | 6.10 | -1.18 | 262 |
| 20261228/00 | 6 | 5 | 0.28 | -12.48 | -12.21 | -12.38 | +0.18 | 467 |
| 20261228/01 | 5 | 0 | 0.81 | -3.58 | -2.76 | -3.31 | +nan | 464 |
| 20261228/02 | 5 | 2 | 0.33 | -0.87 | -0.54 | -0.75 | -0.50 | 445 |
| 20261228/08 | 4 | 0 | 0.22 | -1.43 | -1.20 | -1.36 | +nan | 443 |
| 20261228/09 | 4 | 3 | 0.23 | -4.32 | -4.08 | -4.25 | -1.30 | 251 |
| 20261228/10 | 6 | 13 | 1.97 | 2.04 | 4.01 | 2.75 | +0.06 | 205 |
| 20261228/11 | 7 | 3 | 7.51 | -1.23 | 6.28 | 1.68 | -1.00 | 310 |
| 20261228/12 | 7 | 0 | 4.35 | 2.77 | 7.13 | 4.54 | +nan | 312 |
| 20261228/13 | 7 | 2 | 0.43 | 1.28 | 1.71 | 1.43 | +0.50 | 303 |
| 20261228/13 | 7 | 3 | 0.19 | -1.62 | -1.42 | -1.54 | -0.37 | 319 |
| 20261228/14 | 7 | 1 | 0.61 | 1.73 | 2.34 | 1.98 | -0.35 | 316 |
| 20261228/15 | 7 | 0 | 0.65 | -7.63 | -6.98 | -7.39 | +nan | 309 |
| 20261228/16 | 7 | 1 | 1.24 | -4.55 | -3.31 | -4.05 | +1.50 | 297 |
| 20261228/17 | 8 | 7 | 1.24 | 2.20 | 3.43 | 2.63 | -2.45 | 354 |
| 20261228/18 | 8 | 1 | 1.67 | -9.82 | -8.15 | -9.19 | -0.55 | 351 |
| 20261228/19 | 8 | 0 | 0.20 | 5.47 | 5.67 | 5.56 | +nan | 356 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.29 | -48.09 | -41.80 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.76 | -31.54 | -26.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 7.45 | -25.25 | -17.81 |
| Will Paul win by KO/TKO/DQ? | 3.66 | -21.14 | -17.49 |
| Will Spider-Man die in Avengers: Doomsday? | 4.58 | -21.86 | -17.28 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.46 | -20.72 | -17.26 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.31 | -16.85 | -12.54 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -9.94 | -9.19 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.50 | 2.11 | 5.61 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.91 | 3.86 | 5.77 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 2.78 | 3.20 | 5.98 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 9.53 | -0.46 | 9.08 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will Jake Paul win by decision? | 1.85 | 36.63 | 38.48 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 10.76 | 32.84 | 43.59 |
| Will 4 Jensen Huang affairs be reported by December 31? | 15.76 | 43.24 | 59.00 |