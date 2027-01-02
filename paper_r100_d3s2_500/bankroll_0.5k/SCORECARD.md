# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 330 (283.7 h of data).
- **Reward:** $237.69 (pessimistic $87.17, optimistic $364.82).
- **Fill PnL** (marked to mid): $-212.42 on 757 fills, $17,966 traded.
- **Net:** $25.27, pessimistic $-125.25. That is about $2 per day (pessimistic $-11).
- **Hours with a positive net:** 217 of 330.

- **Open inventory now:** $422.98 across 30 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $12.35, pessimistic $-138.17. Inventory at liquidation $410.06 against $422.98 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +5.05% (pessimistic -25.05%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.8 h of data).
- **Reward:** $32.28 (pessimistic $10.84, optimistic $46.69).
- **Fill PnL** (marked to mid): $-38.23 on 142 fills, $4,253 traded.
- **Net:** $-5.95, pessimistic $-27.39. That is about $-7 per day (pessimistic $-33).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/04 | 9 | 2 | 0.81 | -2.09 | -1.29 | -1.83 | +2.59 | 250 |
| 20261231/05 | 10 | 4 | 0.37 | 4.45 | 4.82 | 4.57 | +1.50 | 250 |
| 20261231/05 | 10 | 6 | 1.48 | -4.12 | -2.65 | -3.59 | -1.66 | 322 |
| 20261231/06 | 9 | 4 | 0.47 | 2.41 | 2.87 | 2.57 | +0.36 | 264 |
| 20261231/07 | 10 | 1 | 2.69 | 0.97 | 3.66 | 2.06 | +1.00 | 273 |
| 20261231/08 | 10 | 5 | 1.50 | -4.30 | -2.80 | -3.77 | -0.76 | 269 |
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
| Anthropic announces its own chip before 2028? | 15.70 | -5.75 | 9.95 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will Trump veto the chip export bill? | 5.33 | 7.14 | 12.48 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 16.17 | -0.10 | 16.07 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.89 | 2.55 | 22.44 |
| Israel x Iran ceasefire continues through January 1, 2027? | 10.24 | 12.82 | 23.06 |
| Will Jake Paul win by decision? | 1.85 | 36.63 | 38.48 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 10.76 | 32.84 | 43.59 |