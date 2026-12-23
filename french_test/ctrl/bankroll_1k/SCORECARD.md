# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/23.

## Since start
- **Hours replayed:** 154 (133.0 h of data).
- **Reward:** $489.96 (pessimistic $204.09, optimistic $742.62).
- **Fill PnL** (marked to mid): $-544.53 on 966 fills, $19,535 traded.
- **Net:** $-54.57, pessimistic $-340.45. That is about $-10 per day (pessimistic $-61).
- **Hours with a positive net:** 87 of 154.

- **Open inventory now:** $344.45 across 21 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-62.86, pessimistic $-348.74. Inventory at liquidation $336.16 against $344.45 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -5.46% (pessimistic -34.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $81.41 (pessimistic $34.48, optimistic $125.74).
- **Fill PnL** (marked to mid): $-94.56 on 141 fills, $2,800 traded.
- **Net:** $-13.15, pessimistic $-60.09. That is about $-16 per day (pessimistic $-72).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/23 | 17 | 4 | 2.33 | -66.54 | -64.21 | -65.72 | -1.07 | 440 |
| 20261222/00 | 18 | 11 | 2.69 | -12.75 | -10.06 | -11.68 | -2.78 | 485 |
| 20261222/01 | 19 | 10 | 3.55 | -0.03 | 3.52 | 1.32 | -0.20 | 448 |
| 20261222/02 | 19 | 6 | 3.16 | -7.95 | -4.79 | -6.61 | -3.54 | 451 |
| 20261222/03 | 20 | 2 | 2.75 | -1.53 | 1.22 | -0.33 | -6.08 | 434 |
| 20261222/04 | 20 | 9 | 2.35 | -1.62 | 0.73 | -0.71 | -3.75 | 492 |
| 20261222/04 | 20 | 4 | 0.80 | 9.55 | 10.35 | 9.85 | +0.53 | 401 |
| 20261222/05 | 20 | 18 | 4.40 | -28.08 | -23.68 | -26.24 | -4.88 | 408 |
| 20261222/06 | 20 | 7 | 4.41 | 4.33 | 8.75 | 6.32 | -0.21 | 375 |
| 20261222/07 | 21 | 9 | 4.26 | -5.40 | -1.13 | -3.63 | -3.38 | 356 |
| 20261222/08 | 21 | 6 | 3.41 | -1.87 | 1.54 | -0.62 | -0.83 | 378 |
| 20261222/09 | 21 | 3 | 2.38 | 3.10 | 5.49 | 4.02 | -1.35 | 377 |
| 20261222/10 | 19 | 0 | 0.75 | 1.46 | 2.21 | 1.74 | +nan | 379 |
| 20261222/10 | 18 | 16 | 2.97 | 9.36 | 12.33 | 10.52 | -1.04 | 365 |
| 20261222/11 | 18 | 2 | 3.70 | -4.68 | -0.98 | -3.22 | -0.06 | 364 |
| 20261222/12 | 20 | 7 | 2.84 | 0.17 | 3.00 | 1.29 | -2.12 | 446 |
| 20261222/13 | 19 | 4 | 3.19 | -33.50 | -30.31 | -32.23 | -3.73 | 462 |
| 20261222/14 | 19 | 15 | 2.46 | -2.55 | -0.09 | -1.61 | -0.19 | 466 |
| 20261222/15 | 21 | 0 | 1.31 | -5.28 | -3.96 | -4.76 | +nan | 461 |
| 20261222/15 | 19 | 14 | 2.23 | -15.26 | -13.03 | -14.39 | -2.47 | 553 |
| 20261222/16 | 20 | 24 | 4.96 | -28.21 | -23.25 | -26.14 | -0.87 | 470 |
| 20261222/17 | 24 | 8 | 6.23 | 7.10 | 13.33 | 9.83 | +0.41 | 318 |
| 20261222/18 | 25 | 11 | 6.37 | -8.56 | -2.19 | -5.59 | -1.76 | 382 |
| 20261222/19 | 24 | 23 | 7.10 | -26.04 | -18.94 | -23.14 | -2.00 | 436 |
| 20261222/20 | 24 | 8 | 4.45 | 0.51 | 4.96 | 2.24 | +0.40 | 394 |
| 20261222/20 | 23 | 3 | 0.07 | -3.16 | -3.09 | -3.13 | -4.00 | 398 |
| 20261222/21 | 0 | 0 | 0.00 | -17.42 | -17.42 | -17.42 | +nan | 380 |
| 20261222/21 | 24 | 20 | 3.50 | 4.62 | 8.12 | 5.94 | -0.15 | 508 |
| 20261222/22 | 25 | 19 | 4.17 | -19.33 | -15.15 | -17.62 | -1.25 | 326 |
| 20261222/23 | 26 | 4 | 4.86 | -2.35 | 2.51 | -0.22 | -0.52 | 329 |
| 20261223/00 | 26 | 10 | 4.44 | -6.26 | -1.83 | -4.50 | +0.23 | 446 |
| 20261223/01 | 26 | 7 | 5.23 | -14.02 | -8.79 | -11.76 | -1.69 | 543 |
| 20261223/02 | 25 | 7 | 2.86 | -5.71 | -2.84 | -4.55 | -2.89 | 513 |
| 20261223/03 | 23 | 0 | 1.62 | 5.65 | 7.27 | 6.29 | +nan | 519 |
| 20261223/04 | 23 | 11 | 3.81 | -6.52 | -2.71 | -5.08 | -0.91 | 519 |
| 20261223/05 | 21 | 9 | 6.78 | -5.96 | 0.82 | -3.14 | -1.12 | 458 |
| 20261223/06 | 21 | 14 | 4.40 | -21.00 | -16.60 | -19.18 | -0.99 | 479 |
| 20261223/07 | 22 | 6 | 3.22 | -4.26 | -1.04 | -2.93 | -1.39 | 409 |
| 20261223/08 | 22 | 2 | 3.50 | 2.78 | 6.28 | 4.31 | +1.35 | 387 |
| 20261223/09 | 23 | 0 | 0.54 | -1.10 | -0.57 | -0.91 | +nan | 386 |
| 20261223/09 | 24 | 1 | 2.87 | -4.09 | -1.22 | -2.81 | +1.00 | 384 |
| 20261223/10 | 25 | 3 | 3.36 | 0.30 | 3.66 | 1.73 | -3.44 | 404 |
| 20261223/11 | 22 | 0 | 3.83 | 0.09 | 3.92 | 1.86 | +nan | 405 |
| 20261223/12 | 21 | 2 | 5.19 | 1.69 | 6.88 | 4.07 | +0.51 | 430 |
| 20261223/13 | 22 | 0 | 4.30 | 2.00 | 6.30 | 3.96 | +nan | 432 |
| 20261223/14 | 22 | 0 | 2.60 | 0.92 | 3.52 | 2.06 | +nan | 433 |
| 20261223/14 | 22 | 7 | 1.67 | -0.49 | 1.18 | 0.25 | -0.04 | 524 |
| 20261223/15 | 23 | 8 | 4.16 | -1.47 | 2.69 | 0.45 | -1.07 | 344 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 42.27 | -76.33 | -34.06 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 11.34 | -39.66 | -28.32 |
| Will Trump veto the chip export bill? | 5.42 | -31.16 | -25.74 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 10.25 | -34.97 | -24.71 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 13.92 | -34.79 | -20.87 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 4.33 | -23.92 | -19.58 |
| Taylor Swift pregnant by June 30, 2027? | 5.17 | -21.43 | -16.26 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 9.28 | -25.36 | -16.09 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 8.96 | 0.53 | 9.48 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.88 | 3.18 | 11.06 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 3.14 | 9.61 | 12.75 |
| O/U 7.5 Rounds | 16.82 | -2.98 | 13.84 |
| Will 4 Jensen Huang affairs be reported by December 31? | 11.59 | 3.00 | 14.59 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 17.94 | 2.75 | 20.69 |
| Will Loki die in Avengers: Doomsday? | 25.82 | 13.19 | 39.01 |
| Will Spider-Man die in Avengers: Doomsday? | 44.59 | 3.92 | 48.51 |