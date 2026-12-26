# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 172 (147.7 h of data).
- **Reward:** $95.83 (pessimistic $36.64, optimistic $152.47).
- **Fill PnL** (marked to mid): $-100.86 on 238 fills, $5,332 traded.
- **Net:** $-5.04, pessimistic $-64.22. That is about $-1 per day (pessimistic $-10).
- **Hours with a positive net:** 113 of 172.

- **Open inventory now:** $393.94 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-13.37, pessimistic $-72.55. Inventory at liquidation $385.61 against $393.94 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -1.01% (pessimistic -12.84%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $7.94 (pessimistic $2.99, optimistic $11.80).
- **Fill PnL** (marked to mid): $-4.58 on 34 fills, $555 traded.
- **Net:** $3.36, pessimistic $-1.60. That is about $4 per day (pessimistic $-2).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/16 | 7 | 0 | 0.06 | 0.51 | 0.57 | 0.53 | +nan | 391 |
| 20261224/16 | 7 | 0 | 0.07 | -2.33 | -2.25 | -2.30 | +nan | 389 |
| 20261224/17 | 7 | 0 | 0.20 | 0.00 | 0.20 | 0.07 | +nan | 389 |
| 20261224/18 | 7 | 4 | 0.25 | 2.31 | 2.56 | 2.39 | +0.99 | 402 |
| 20261224/19 | 5 | 0 | 0.13 | 4.47 | 4.60 | 4.51 | +nan | 406 |
| 20261224/20 | 5 | 1 | 0.18 | -1.72 | -1.54 | -1.67 | +0.50 | 439 |
| 20261224/21 | 5 | 0 | 0.07 | 0.79 | 0.87 | 0.82 | +nan | 440 |
| 20261224/21 | 5 | 0 | 0.02 | -0.00 | 0.02 | 0.01 | +nan | 440 |
| 20261224/22 | 6 | 0 | 0.22 | 11.38 | 11.60 | 11.48 | +nan | 451 |
| 20261224/23 | 4 | 6 | 0.24 | -9.32 | -9.08 | -9.26 | +0.25 | 443 |
| 20261225/00 | 3 | 0 | 0.07 | 0.00 | 0.07 | 0.02 | +nan | 443 |
| 20261225/01 | 3 | 0 | 0.11 | -1.06 | -0.96 | -1.03 | +nan | 442 |
| 20261225/02 | 4 | 1 | 0.15 | 0.06 | 0.21 | 0.11 | -0.00 | 450 |
| 20261225/03 | 3 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 450 |
| 20261225/03 | 3 | 0 | 0.08 | -1.06 | -0.99 | -1.04 | +nan | 449 |
| 20261225/04 | 3 | 0 | 0.08 | 1.06 | 1.14 | 1.09 | +nan | 450 |
| 20261225/05 | 3 | 0 | 0.10 | -1.06 | -0.97 | -1.03 | +nan | 449 |
| 20261225/06 | 4 | 0 | 0.28 | 6.00 | 6.28 | 6.10 | +nan | 455 |
| 20261225/07 | 4 | 3 | 0.25 | 0.91 | 1.15 | 1.00 | +0.00 | 447 |
| 20261225/08 | 3 | 0 | 0.08 | 2.13 | 2.21 | 2.15 | +nan | 449 |
| 20261225/08 | 4 | 0 | 0.05 | 1.37 | 1.42 | 1.39 | +nan | 450 |
| 20261225/09 | 4 | 3 | 0.13 | 0.67 | 0.80 | 0.71 | +1.00 | 497 |
| 20261225/10 | 4 | 0 | 0.13 | -1.13 | -1.00 | -1.09 | +nan | 496 |
| 20261225/11 | 4 | 0 | 0.12 | 0.78 | 0.91 | 0.82 | +nan | 497 |
| 20261225/12 | 4 | 1 | 0.12 | 1.58 | 1.69 | 1.62 | -1.00 | 451 |
| 20261225/13 | 4 | 0 | 0.06 | -0.27 | -0.22 | -0.26 | +nan | 451 |
| 20261225/17 | 3 | 0 | 0.03 | -4.26 | -4.23 | -4.25 | +nan | 446 |
| 20261225/18 | 3 | 0 | 0.09 | -2.13 | -2.04 | -2.10 | +nan | 444 |
| 20261225/19 | 3 | 0 | 0.11 | 0.00 | 0.11 | 0.03 | +nan | 444 |
| 20261225/20 | 4 | 0 | 0.16 | -5.09 | -4.92 | -5.03 | +nan | 439 |
| 20261225/21 | 4 | 2 | 0.34 | 2.80 | 3.14 | 2.92 | +0.00 | 428 |
| 20261225/22 | 4 | 0 | 0.30 | 0.83 | 1.13 | 0.95 | +nan | 429 |
| 20261225/22 | 4 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 429 |
| 20261225/23 | 4 | 0 | 0.33 | 0.83 | 1.15 | 0.97 | +nan | 430 |
| 20261226/00 | 4 | 1 | 0.07 | -0.16 | -0.08 | -0.13 | -1.00 | 411 |
| 20261226/01 | 5 | 0 | 0.06 | 1.17 | 1.23 | 1.19 | +nan | 412 |
| 20261226/02 | 5 | 2 | 0.17 | -7.12 | -6.95 | -7.05 | -0.00 | 460 |
| 20261226/03 | 4 | 1 | 0.14 | 3.46 | 3.60 | 3.51 | +0.50 | 403 |
| 20261226/04 | 4 | 0 | 0.03 | -0.00 | 0.03 | 0.01 | +nan | 403 |
| 20261226/04 | 4 | 0 | 0.08 | -7.45 | -7.37 | -7.43 | +nan | 396 |
| 20261226/05 | 5 | 1 | 1.51 | 2.13 | 3.64 | 2.76 | +0.50 | 333 |
| 20261226/06 | 5 | 4 | 1.31 | 6.13 | 7.44 | 6.56 | +0.45 | 401 |
| 20261226/07 | 4 | 13 | 0.77 | -0.17 | 0.60 | 0.10 | -1.24 | 414 |
| 20261226/08 | 4 | 4 | 0.64 | -1.01 | -0.37 | -0.78 | -2.98 | 398 |
| 20261226/09 | 4 | 3 | 0.38 | 0.92 | 1.30 | 1.06 | +0.76 | 396 |
| 20261226/09 | 5 | 1 | 0.07 | 1.96 | 2.03 | 1.99 | +1.50 | 395 |
| 20261226/10 | 5 | 0 | 0.49 | 1.06 | 1.56 | 1.29 | +nan | 396 |
| 20261226/11 | 5 | 1 | 0.65 | 0.21 | 0.86 | 0.46 | +1.00 | 394 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.29 | -48.09 | -41.80 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.76 | -31.54 | -26.78 |
| Will Paul win by KO/TKO/DQ? | 3.66 | -21.14 | -17.49 |
| Will Spider-Man die in Avengers: Doomsday? | 4.58 | -21.86 | -17.28 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.46 | -20.72 | -17.26 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.31 | -16.85 | -12.54 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -9.94 | -9.19 |
| Will PPI YoY be 5.2% or less in December? | 1.19 | -7.00 | -5.81 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.16 | -0.53 | 3.63 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.50 | 2.11 | 5.61 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.91 | 3.86 | 5.77 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 4.22 | 2.97 | 7.19 |
| Will Trump veto the chip export bill? | 4.42 | 4.42 | 8.84 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will Jake Paul win by decision? | 1.85 | 36.63 | 38.48 |
| Will 4 Jensen Huang affairs be reported by December 31? | 12.45 | 45.20 | 57.66 |