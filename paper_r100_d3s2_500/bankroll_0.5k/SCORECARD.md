# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 95 (81.5 h of data).
- **Reward:** $77.15 (pessimistic $29.90, optimistic $124.77).
- **Fill PnL** (marked to mid): $-159.47 on 175 fills, $4,261 traded.
- **Net:** $-82.32, pessimistic $-129.58. That is about $-24 per day (pessimistic $-38).
- **Hours with a positive net:** 59 of 95.

- **Open inventory now:** $470.82 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-94.48, pessimistic $-141.74. Inventory at liquidation $458.66 against $470.82 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -16.46% (pessimistic -25.92%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $16.80 (pessimistic $6.14, optimistic $26.18).
- **Fill PnL** (marked to mid): $-25.37 on 46 fills, $885 traded.
- **Net:** $-8.58, pessimistic $-19.23. That is about $-10 per day (pessimistic $-23).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/15 | 4 | 3 | 0.84 | -0.41 | 0.43 | -0.06 | +0.58 | 280 |
| 20261221/15 | 5 | 0 | 0.65 | -5.22 | -4.57 | -4.95 | +nan | 274 |
| 20261221/16 | 5 | 0 | 1.05 | 1.18 | 2.23 | 1.60 | +nan | 276 |
| 20261221/17 | 5 | 0 | 0.93 | -1.35 | -0.42 | -0.99 | +nan | 274 |
| 20261221/18 | 5 | 1 | 1.07 | 9.67 | 10.75 | 10.09 | +2.00 | 262 |
| 20261221/19 | 5 | 5 | 0.93 | -20.68 | -19.74 | -20.30 | +0.03 | 282 |
| 20261221/20 | 5 | 0 | 1.07 | -1.93 | -0.87 | -1.48 | +nan | 280 |
| 20261221/23 | 6 | 2 | 1.84 | -23.57 | -21.73 | -22.96 | -0.65 | 272 |
| 20261222/00 | 6 | 2 | 1.22 | -8.74 | -7.52 | -8.30 | -1.27 | 299 |
| 20261222/01 | 5 | 8 | 0.78 | 5.51 | 6.29 | 5.79 | -0.26 | 313 |
| 20261222/02 | 7 | 3 | 0.33 | -6.00 | -5.67 | -5.88 | +0.80 | 376 |
| 20261222/03 | 6 | 5 | 0.25 | -10.77 | -10.52 | -10.68 | -1.35 | 381 |
| 20261222/04 | 5 | 2 | 0.48 | 3.42 | 3.90 | 3.59 | -1.75 | 495 |
| 20261222/04 | 4 | 2 | 0.08 | 9.34 | 9.42 | 9.37 | -0.50 | 459 |
| 20261222/05 | 5 | 6 | 0.40 | -20.73 | -20.33 | -20.58 | -1.41 | 354 |
| 20261222/06 | 5 | 1 | 0.42 | 0.42 | 0.84 | 0.55 | -0.85 | 349 |
| 20261222/07 | 5 | 6 | 1.12 | -1.53 | -0.41 | -1.17 | -1.96 | 275 |
| 20261222/08 | 6 | 6 | 1.57 | -2.40 | -0.83 | -1.86 | +0.50 | 361 |
| 20261222/09 | 6 | 0 | 0.39 | -0.75 | -0.37 | -0.61 | +nan | 360 |
| 20261222/10 | 7 | 0 | 0.09 | -1.60 | -1.51 | -1.56 | +nan | 359 |
| 20261222/10 | 7 | 4 | 0.82 | -0.58 | 0.23 | -0.27 | -0.16 | 446 |
| 20261222/11 | 5 | 4 | 0.68 | 1.63 | 2.31 | 1.86 | -0.92 | 360 |
| 20261222/12 | 6 | 1 | 0.78 | -0.19 | 0.58 | 0.10 | +1.25 | 352 |
| 20261222/13 | 6 | 0 | 0.81 | -1.13 | -0.32 | -0.85 | +nan | 351 |
| 20261222/14 | 7 | 0 | 0.36 | -1.21 | -0.85 | -1.07 | +nan | 350 |
| 20261222/15 | 7 | 0 | 0.37 | 0.78 | 1.14 | 0.92 | +nan | 351 |
| 20261222/15 | 7 | 0 | 0.43 | 0.00 | 0.43 | 0.19 | +nan | 351 |
| 20261222/16 | 7 | 2 | 1.18 | 2.41 | 3.60 | 2.87 | -1.50 | 351 |
| 20261222/17 | 7 | 3 | 1.85 | -5.80 | -3.95 | -5.12 | +0.28 | 356 |
| 20261222/18 | 6 | 0 | 1.68 | -4.65 | -2.97 | -4.05 | +nan | 352 |
| 20261222/19 | 7 | 6 | 1.40 | 1.62 | 3.01 | 2.12 | -8.03 | 263 |
| 20261222/20 | 7 | 7 | 0.67 | 1.99 | 2.66 | 2.24 | +0.58 | 374 |
| 20261222/20 | 7 | 1 | 0.03 | 1.20 | 1.23 | 1.20 | +1.25 | 384 |
| 20261222/21 | 7 | 2 | 1.08 | -3.28 | -2.20 | -2.87 | -0.37 | 460 |
| 20261222/22 | 7 | 0 | 0.55 | 2.89 | 3.44 | 3.11 | +nan | 462 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.29 | -48.09 | -41.80 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.76 | -31.54 | -26.78 |
| Will Spider-Man die in Avengers: Doomsday? | 4.58 | -21.86 | -17.28 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.31 | -16.85 | -12.54 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.56 | -13.74 | -11.17 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -9.94 | -9.19 |
| Anthropic announces its own chip before 2028? | 5.89 | -13.50 | -7.61 |
| Will PPI YoY be 5.2% or less in December? | 0.59 | -7.00 | -6.41 |
| Will the median home value in the US be less than $403,000 on December 31? | 2.08 | 0.00 | 2.08 |
| Will India’s Unemployment Rate increase in December? | 2.09 | 0.00 | 2.09 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 2.53 | 0.00 | 2.53 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.94 | -1.05 | 2.89 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.50 | 2.11 | 5.61 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.91 | 3.86 | 5.77 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will 4 Jensen Huang affairs be reported by December 31? | 7.00 | 7.04 | 14.03 |