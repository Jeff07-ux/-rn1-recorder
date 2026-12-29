# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 243 (208.9 h of data).
- **Reward:** $159.83 (pessimistic $60.66, optimistic $250.09).
- **Fill PnL** (marked to mid): $-109.02 on 477 fills, $9,967 traded.
- **Net:** $50.81, pessimistic $-48.36. That is about $6 per day (pessimistic $-6).
- **Hours with a positive net:** 161 of 243.

- **Open inventory now:** $416.87 across 20 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $34.77, pessimistic $-64.40. Inventory at liquidation $400.83 against $416.87 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +10.16% (pessimistic -9.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $29.05 (pessimistic $11.05, optimistic $43.99).
- **Fill PnL** (marked to mid): $-2.43 on 44 fills, $1,107 traded.
- **Net:** $26.62, pessimistic $8.62. That is about $31 per day (pessimistic $10).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261228/19 | 8 | 0 | 1.52 | 2.38 | 3.89 | 2.98 | +nan | 359 |
| 20261228/20 | 8 | 4 | 1.10 | 7.40 | 8.50 | 7.78 | +0.47 | 344 |
| 20261228/21 | 7 | 3 | 0.73 | -1.60 | -0.86 | -1.29 | -4.00 | 274 |
| 20261228/22 | 7 | 1 | 1.36 | 0.30 | 1.66 | 0.84 | -1.00 | 230 |
| 20261228/23 | 7 | 0 | 1.43 | 0.86 | 2.29 | 1.42 | +nan | 231 |
| 20261229/00 | 7 | 2 | 1.04 | -0.17 | 0.87 | 0.20 | +0.50 | 239 |
| 20261229/00 | 8 | 1 | 0.79 | 0.99 | 1.78 | 1.28 | -0.00 | 230 |
| 20261229/01 | 7 | 2 | 1.17 | 0.88 | 2.05 | 1.28 | +1.00 | 232 |
| 20261229/02 | 6 | 0 | 0.24 | 0.40 | 0.63 | 0.49 | +nan | 232 |
| 20261229/03 | 6 | 0 | 0.74 | 0.08 | 0.82 | 0.33 | +nan | 232 |
| 20261229/04 | 6 | 7 | 7.27 | 3.06 | 10.33 | 5.87 | -0.09 | 335 |
| 20261229/05 | 6 | 5 | 4.33 | -5.80 | -1.47 | -4.13 | -0.17 | 418 |
| 20261229/05 | 6 | 0 | 0.05 | 0.00 | 0.05 | 0.02 | +nan | 418 |
| 20261229/06 | 6 | 2 | 0.56 | 0.77 | 1.33 | 0.99 | +0.35 | 416 |
| 20261229/07 | 6 | 2 | 0.38 | 1.44 | 1.82 | 1.56 | +0.95 | 417 |
| 20261229/08 | 5 | 0 | 0.10 | -0.47 | -0.36 | -0.43 | +nan | 417 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.29 | -48.09 | -41.80 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.76 | -31.54 | -26.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 7.45 | -25.64 | -18.19 |
| Will Paul win by KO/TKO/DQ? | 3.66 | -21.14 | -17.49 |
| Will Spider-Man die in Avengers: Doomsday? | 4.58 | -21.86 | -17.28 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.46 | -20.72 | -17.26 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.31 | -16.85 | -12.54 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -9.94 | -9.19 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 2.78 | 3.20 | 5.98 |
| Will Trump veto the chip export bill? | 4.84 | 1.78 | 6.62 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 5.65 | 1.00 | 6.65 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 10.64 | -1.01 | 9.63 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will Jake Paul win by decision? | 1.85 | 36.63 | 38.48 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 10.76 | 32.84 | 43.59 |
| Will 4 Jensen Huang affairs be reported by December 31? | 16.98 | 47.61 | 64.59 |