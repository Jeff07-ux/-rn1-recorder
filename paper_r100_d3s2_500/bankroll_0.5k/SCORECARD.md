# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 130 (111.7 h of data).
- **Reward:** $85.69 (pessimistic $32.92, optimistic $137.83).
- **Fill PnL** (marked to mid): $-107.80 on 191 fills, $4,531 traded.
- **Net:** $-22.12, pessimistic $-74.89. That is about $-5 per day (pessimistic $-16).
- **Hours with a positive net:** 84 of 130.

- **Open inventory now:** $439.19 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-33.15, pessimistic $-85.92. Inventory at liquidation $428.16 against $439.19 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -4.42% (pessimistic -14.98%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $5.09 (pessimistic $1.77, optimistic $7.59).
- **Fill PnL** (marked to mid): $41.07 on 11 fills, $190 traded.
- **Net:** $46.16, pessimistic $42.84. That is about $53 per day (pessimistic $49).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/23 | 7 | 2 | 0.60 | -1.73 | -1.13 | -1.52 | -1.55 | 462 |
| 20261223/00 | 8 | 1 | 0.36 | -8.18 | -7.82 | -8.05 | +1.65 | 438 |
| 20261223/01 | 8 | 2 | 0.41 | 4.12 | 4.53 | 4.28 | +0.40 | 355 |
| 20261223/02 | 8 | 1 | 0.36 | -0.30 | 0.06 | -0.18 | -2.00 | 339 |
| 20261223/03 | 7 | 0 | 0.10 | 0.00 | 0.10 | 0.04 | +nan | 339 |
| 20261223/04 | 7 | 0 | 0.17 | -0.00 | 0.17 | 0.06 | +nan | 339 |
| 20261223/05 | 7 | 3 | 1.39 | -10.29 | -8.91 | -9.80 | -1.80 | 385 |
| 20261223/06 | 8 | 11 | 1.08 | -8.80 | -7.72 | -8.44 | -2.40 | 423 |
| 20261223/07 | 6 | 0 | 0.45 | 1.81 | 2.26 | 1.96 | +nan | 425 |
| 20261223/08 | 7 | 0 | 0.57 | 3.62 | 4.18 | 3.83 | +nan | 428 |
| 20261223/09 | 7 | 0 | 0.07 | -0.00 | 0.07 | 0.02 | +nan | 428 |
| 20261223/09 | 8 | 5 | 0.81 | 0.80 | 1.62 | 1.11 | +0.52 | 473 |
| 20261223/10 | 8 | 0 | 0.83 | -2.36 | -1.52 | -2.07 | +nan | 471 |
| 20261223/11 | 7 | 1 | 0.83 | 0.98 | 1.81 | 1.26 | -0.50 | 450 |
| 20261223/12 | 7 | 0 | 0.68 | 7.10 | 7.78 | 7.36 | +nan | 457 |
| 20261223/13 | 7 | 0 | 0.30 | -3.15 | -2.86 | -3.04 | +nan | 454 |
| 20261223/14 | 7 | 0 | 0.19 | -4.86 | -4.67 | -4.80 | +nan | 449 |
| 20261223/14 | 7 | 3 | 0.18 | 0.71 | 0.89 | 0.78 | +0.50 | 411 |
| 20261223/15 | 7 | 1 | 0.41 | 4.62 | 5.03 | 4.79 | +13.00 | 411 |
| 20261223/16 | 7 | 0 | 0.31 | -0.00 | 0.31 | 0.10 | +nan | 411 |
| 20261223/17 | 7 | 0 | 0.17 | 0.58 | 0.74 | 0.64 | +nan | 411 |
| 20261223/18 | 7 | 0 | 0.17 | 0.93 | 1.10 | 0.99 | +nan | 412 |
| 20261223/19 | 7 | 0 | 0.18 | 3.70 | 3.89 | 3.77 | +nan | 416 |
| 20261223/19 | 7 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 416 |
| 20261223/20 | 7 | 0 | 0.13 | 1.85 | 1.98 | 1.90 | +nan | 418 |
| 20261223/21 | 7 | 0 | 0.22 | 2.88 | 3.10 | 2.95 | +nan | 421 |
| 20261223/22 | 7 | 0 | 0.19 | 5.45 | 5.64 | 5.51 | +nan | 426 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.29 | -48.09 | -41.80 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.76 | -31.54 | -26.78 |
| Will Spider-Man die in Avengers: Doomsday? | 4.58 | -21.86 | -17.28 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.31 | -16.85 | -12.54 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.56 | -13.74 | -11.17 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -9.94 | -9.19 |
| Anthropic announces its own chip before 2028? | 6.96 | -13.50 | -6.54 |
| Will PPI YoY be 5.2% or less in December? | 0.59 | -7.00 | -6.41 |
| Will India’s Unemployment Rate increase in December? | 2.09 | 0.00 | 2.09 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 2.53 | 0.00 | 2.53 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.16 | -0.53 | 3.63 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.50 | 2.11 | 5.61 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.91 | 3.86 | 5.77 |
| Will Paul win by KO/TKO/DQ? | 3.60 | 3.26 | 6.86 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will 4 Jensen Huang affairs be reported by December 31? | 9.94 | 52.92 | 62.86 |