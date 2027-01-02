# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 336 (288.8 h of data).
- **Reward:** $239.83 (pessimistic $87.92, optimistic $368.03).
- **Fill PnL** (marked to mid): $-206.14 on 761 fills, $18,229 traded.
- **Net:** $33.69, pessimistic $-118.23. That is about $3 per day (pessimistic $-10).
- **Hours with a positive net:** 222 of 336.

- **Open inventory now:** $393.44 across 30 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $21.99, pessimistic $-129.93. Inventory at liquidation $381.74 against $393.44 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +6.74% (pessimistic -23.65%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $30.02 (pessimistic $10.29, optimistic $44.56).
- **Fill PnL** (marked to mid): $-23.18 on 128 fills, $4,116 traded.
- **Net:** $6.84, pessimistic $-12.88. That is about $8 per day (pessimistic $-15).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/09 | 10 | 5 | 4.21 | -12.99 | -8.78 | -11.49 | -1.23 | 401 |
| 20261231/10 | 10 | 2 | 1.66 | -6.80 | -5.14 | -6.20 | -1.46 | 344 |
| 20261231/11 | 10 | 1 | 1.41 | -0.23 | 1.18 | 0.22 | -2.00 | 299 |
| 20261231/12 | 10 | 7 | 1.31 | 1.20 | 2.52 | 1.62 | -0.61 | 363 |
| 20261231/13 | 11 | 3 | 0.80 | 2.17 | 2.97 | 2.41 | -1.90 | 319 |
| 20261231/14 | 10 | 0 | 0.69 | -0.87 | -0.18 | -0.71 | +nan | 318 |
| 20261231/15 | 10 | 0 | 0.60 | 0.53 | 1.13 | 0.69 | +nan | 318 |
| 20261231/16 | 10 | 0 | 0.28 | 0.12 | 0.39 | 0.18 | +nan | 319 |
| 20261231/16 | 10 | 0 | 0.38 | -0.31 | 0.07 | -0.23 | +nan | 318 |
| 20261231/17 | 10 | 0 | 0.56 | 0.57 | 1.13 | 0.69 | +nan | 319 |
| 20261231/18 | 10 | 0 | 0.71 | 0.90 | 1.60 | 1.07 | +nan | 320 |
| 20261231/19 | 9 | 10 | 1.09 | -17.02 | -15.93 | -16.66 | -2.39 | 343 |
| 20261231/20 | 10 | 8 | 2.60 | -28.87 | -26.28 | -27.91 | -0.17 | 301 |
| 20261231/21 | 9 | 0 | 0.85 | -0.26 | 0.59 | 0.00 | +nan | 300 |
| 20261231/21 | 9 | 0 | 0.19 | 0.10 | 0.29 | 0.16 | +nan | 300 |
| 20261231/22 | 9 | 3 | 2.01 | -1.86 | 0.15 | -1.18 | +0.30 | 324 |
| 20261231/23 | 8 | 23 | 4.10 | 9.65 | 13.75 | 11.16 | +2.87 | 315 |
| 20270101/00 | 9 | 2 | 0.20 | 0.27 | 0.48 | 0.34 | -0.50 | 307 |
| 20270101/01 | 9 | 1 | 1.14 | -1.03 | 0.11 | -0.71 | -0.00 | 314 |
| 20270101/02 | 9 | 1 | 0.10 | 0.26 | 0.36 | 0.29 | -0.50 | 306 |
| 20270101/03 | 8 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 306 |
| 20270101/09 | 7 | 0 | 0.25 | -8.20 | -7.95 | -8.12 | +nan | 298 |
| 20270101/10 | 8 | 15 | 2.20 | 2.48 | 4.69 | 3.11 | +0.29 | 299 |
| 20270101/11 | 8 | 1 | 0.66 | -2.29 | -1.63 | -2.08 | +1.00 | 299 |
| 20270101/12 | 9 | 3 | 1.04 | 1.24 | 2.28 | 1.54 | +0.75 | 371 |
| 20270101/13 | 8 | 2 | 1.07 | -0.38 | 0.69 | -0.05 | -1.25 | 372 |
| 20270101/14 | 8 | 0 | 0.68 | -10.32 | -9.64 | -10.10 | +nan | 362 |
| 20270101/15 | 8 | 1 | 0.19 | 0.37 | 0.55 | 0.43 | +0.75 | 287 |
| 20270101/15 | 9 | 0 | 0.65 | 0.05 | 0.70 | 0.26 | +nan | 287 |
| 20270101/16 | 9 | 17 | 1.13 | 6.13 | 7.26 | 6.56 | -0.47 | 386 |
| 20270101/17 | 9 | 5 | 2.07 | -6.48 | -4.41 | -5.77 | +1.10 | 374 |
| 20270101/18 | 8 | 13 | 3.46 | -8.07 | -4.61 | -6.77 | -0.10 | 385 |
| 20270101/19 | 8 | 3 | 1.67 | -1.05 | 0.63 | -0.52 | +0.66 | 382 |
| 20270101/20 | 9 | 6 | 1.87 | 1.74 | 3.61 | 2.39 | +0.70 | 400 |
| 20270101/20 | 9 | 7 | 0.93 | -3.36 | -2.44 | -3.05 | +0.57 | 369 |
| 20270101/21 | 9 | 21 | 3.06 | 27.86 | 30.93 | 29.10 | -0.93 | 276 |
| 20270101/22 | 9 | 26 | 3.77 | -39.39 | -35.62 | -38.40 | -1.44 | 323 |
| 20270101/23 | 8 | 6 | 3.55 | -11.39 | -7.84 | -10.15 | -0.26 | 414 |
| 20270102/00 | 6 | 3 | 0.75 | 0.16 | 0.92 | 0.43 | +1.50 | 399 |
| 20270102/01 | 7 | 9 | 1.61 | 12.07 | 13.68 | 12.67 | -0.57 | 404 |
| 20270102/02 | 6 | 2 | 0.18 | 2.26 | 2.44 | 2.33 | +0.50 | 424 |
| 20270102/02 | 6 | 0 | 0.20 | -0.90 | -0.70 | -0.83 | +nan | 423 |
| 20270102/03 | 6 | 1 | 0.08 | 1.11 | 1.19 | 1.13 | -0.50 | 403 |
| 20270102/04 | 5 | 0 | 0.54 | 2.49 | 3.03 | 2.69 | +nan | 406 |
| 20270102/05 | 5 | 1 | 0.49 | 1.15 | 1.64 | 1.31 | +0.50 | 394 |
| 20270102/06 | 6 | 0 | 0.44 | -0.34 | 0.11 | -0.18 | +nan | 394 |
| 20270102/07 | 6 | 1 | 0.33 | -8.10 | -7.78 | -7.99 | +1.00 | 423 |
| 20270102/07 | 5 | 1 | 0.26 | 9.97 | 10.23 | 10.05 | -1.50 | 393 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.29 | -48.09 | -41.80 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.76 | -31.54 | -26.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 7.45 | -25.69 | -18.25 |
| Will Paul win by KO/TKO/DQ? | 3.66 | -21.14 | -17.49 |
| Will Spider-Man die in Avengers: Doomsday? | 4.58 | -21.86 | -17.28 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.46 | -20.72 | -17.26 |
| US x Iran effective ceasefire continues through January 3, 2027? | 0.31 | -15.14 | -14.84 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.31 | -16.85 | -12.54 |
| US x Cuba effective ceasefire continues through January 31, 2027? | 18.64 | -8.24 | 10.40 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will Trump veto the chip export bill? | 5.33 | 6.62 | 11.95 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 16.25 | 1.40 | 17.65 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.89 | 2.55 | 22.44 |
| Israel x Iran ceasefire continues through January 1, 2027? | 10.24 | 12.82 | 23.06 |
| Will Jake Paul win by decision? | 1.85 | 36.63 | 38.48 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 10.76 | 32.84 | 43.59 |