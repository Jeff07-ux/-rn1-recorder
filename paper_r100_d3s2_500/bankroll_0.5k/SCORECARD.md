# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 157 (134.6 h of data).
- **Reward:** $89.11 (pessimistic $34.08, optimistic $142.44).
- **Fill PnL** (marked to mid): $-102.82 on 207 fills, $4,803 traded.
- **Net:** $-13.71, pessimistic $-68.74. That is about $-2 per day (pessimistic $-12).
- **Hours with a positive net:** 102 of 157.

- **Open inventory now:** $429.11 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-26.73, pessimistic $-81.76. Inventory at liquidation $416.09 against $429.11 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -2.74% (pessimistic -13.75%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $3.11 (pessimistic $1.04, optimistic $4.15).
- **Fill PnL** (marked to mid): $-7.19 on 16 fills, $272 traded.
- **Net:** $-4.08, pessimistic $-6.15. That is about $-5 per day (pessimistic $-7).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/23 | 7 | 0 | 0.23 | 1.85 | 2.08 | 1.92 | +nan | 428 |
| 20261224/00 | 7 | 0 | 0.40 | -1.85 | -1.45 | -1.72 | +nan | 426 |
| 20261224/01 | 7 | 0 | 0.36 | -2.88 | -2.52 | -2.76 | +nan | 423 |
| 20261224/01 | 7 | 0 | 0.28 | 0.93 | 1.21 | 1.04 | +nan | 424 |
| 20261224/02 | 7 | 0 | 0.29 | -2.10 | -1.81 | -1.99 | +nan | 422 |
| 20261224/03 | 7 | 0 | 0.27 | -0.82 | -0.55 | -0.72 | +nan | 421 |
| 20261224/04 | 7 | 0 | 0.33 | -7.40 | -7.07 | -7.27 | +nan | 414 |
| 20261224/05 | 7 | 1 | 0.33 | -4.99 | -4.66 | -4.87 | +0.50 | 466 |
| 20261224/06 | 7 | 1 | 0.15 | 8.00 | 8.15 | 8.05 | +0.00 | 447 |
| 20261224/10 | 7 | 0 | 0.02 | 23.33 | 23.35 | 23.33 | +nan | 470 |
| 20261224/11 | 7 | 0 | 0.12 | 1.87 | 1.99 | 1.91 | +nan | 472 |
| 20261224/12 | 6 | 1 | 0.08 | -0.07 | 0.02 | -0.04 | +1.00 | 429 |
| 20261224/13 | 6 | 0 | 0.12 | 2.85 | 2.97 | 2.89 | +nan | 432 |
| 20261224/14 | 6 | 1 | 0.35 | 6.94 | 7.29 | 7.08 | -0.50 | 424 |
| 20261224/15 | 6 | 2 | 0.31 | 1.99 | 2.30 | 2.10 | +0.50 | 390 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.29 | -48.09 | -41.80 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.76 | -31.54 | -26.78 |
| Will Paul win by KO/TKO/DQ? | 3.66 | -21.14 | -17.49 |
| Will Spider-Man die in Avengers: Doomsday? | 4.58 | -21.86 | -17.28 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.13 | -18.82 | -15.69 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.31 | -16.85 | -12.54 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -9.94 | -9.19 |
| Anthropic announces its own chip before 2028? | 7.66 | -15.00 | -7.34 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 2.53 | 0.00 | 2.53 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.16 | -0.53 | 3.63 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.50 | 2.11 | 5.61 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.91 | 3.86 | 5.77 |
| Will Trump veto the chip export bill? | 4.28 | 1.58 | 5.86 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will Jake Paul win by decision? | 1.85 | 36.63 | 38.48 |
| Will 4 Jensen Huang affairs be reported by December 31? | 11.20 | 48.66 | 59.86 |