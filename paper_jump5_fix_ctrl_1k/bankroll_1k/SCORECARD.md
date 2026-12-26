# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 145 (124.4 h of data).
- **Reward:** $615.56 (pessimistic $264.97, optimistic $880.30).
- **Fill PnL** (marked to mid): $-459.58 on 1,264 fills, $24,388 traded.
- **Net:** $155.98, pessimistic $-194.60. That is about $30 per day (pessimistic $-38).
- **Hours with a positive net:** 85 of 145.

- **Open inventory now:** $365.58 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $151.85, pessimistic $-198.73. Inventory at liquidation $361.45 against $365.58 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +15.60% (pessimistic -19.46%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $94.48 (pessimistic $41.02, optimistic $138.51).
- **Fill PnL** (marked to mid): $-15.34 on 329 fills, $6,784 traded.
- **Net:** $79.14, pessimistic $25.67. That is about $91 per day (pessimistic $30).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/15 | 15 | 10 | 4.22 | -5.29 | -1.07 | -3.32 | -1.59 | 525 |
| 20261224/16 | 14 | 0 | 1.07 | -35.59 | -34.52 | -35.17 | +nan | 463 |
| 20261224/16 | 16 | 4 | 2.14 | -11.47 | -9.34 | -10.36 | -3.80 | 618 |
| 20261224/17 | 16 | 16 | 2.94 | 0.65 | 3.59 | 1.83 | -0.15 | 375 |
| 20261224/18 | 19 | 5 | 4.63 | 2.30 | 6.94 | 4.07 | +0.97 | 336 |
| 20261224/19 | 15 | 2 | 4.22 | -0.73 | 3.49 | 1.04 | -5.15 | 391 |
| 20261224/20 | 18 | 10 | 4.57 | -6.90 | -2.33 | -4.93 | -0.62 | 412 |
| 20261224/21 | 16 | 4 | 3.00 | 3.04 | 6.03 | 4.32 | -0.17 | 475 |
| 20261224/21 | 17 | 0 | 0.54 | -4.23 | -3.69 | -3.97 | +nan | 470 |
| 20261224/22 | 19 | 25 | 4.50 | -29.84 | -25.34 | -27.69 | -4.02 | 587 |
| 20261224/23 | 15 | 7 | 5.32 | 1.94 | 7.26 | 3.91 | -1.19 | 466 |
| 20261225/00 | 14 | 1 | 2.87 | 7.28 | 10.15 | 8.57 | -2.50 | 506 |
| 20261225/01 | 12 | 21 | 3.36 | -4.86 | -1.49 | -3.51 | -2.62 | 592 |
| 20261225/02 | 13 | 5 | 5.21 | -4.40 | 0.81 | -3.00 | -6.00 | 497 |
| 20261225/03 | 12 | 0 | 1.91 | -1.66 | 0.25 | -1.04 | +nan | 418 |
| 20261225/03 | 12 | 0 | 4.19 | -1.79 | 2.40 | -0.74 | +nan | 383 |
| 20261225/04 | 13 | 1 | 3.94 | -2.56 | 1.38 | -1.49 | +0.55 | 380 |
| 20261225/05 | 13 | 12 | 4.84 | 2.90 | 7.74 | 4.76 | -2.03 | 500 |
| 20261225/06 | 12 | 14 | 3.72 | -11.27 | -7.55 | -9.80 | -0.51 | 392 |
| 20261225/07 | 15 | 6 | 4.92 | 4.07 | 8.99 | 6.14 | -1.67 | 448 |
| 20261225/08 | 12 | 2 | 2.84 | 5.87 | 8.71 | 6.96 | +1.00 | 437 |
| 20261225/08 | 12 | 2 | 1.30 | 1.94 | 3.24 | 2.41 | +1.00 | 449 |
| 20261225/09 | 12 | 14 | 3.07 | -10.75 | -7.69 | -9.49 | -2.04 | 428 |
| 20261225/10 | 14 | 5 | 4.21 | 0.24 | 4.45 | 1.90 | -1.76 | 414 |
| 20261225/11 | 13 | 11 | 5.43 | -3.02 | 2.41 | -0.81 | -2.06 | 406 |
| 20261225/12 | 14 | 10 | 4.83 | -0.53 | 4.30 | 1.45 | -3.91 | 383 |
| 20261225/13 | 14 | 0 | 2.97 | 4.11 | 7.07 | 5.26 | +nan | 387 |
| 20261225/17 | 14 | 0 | 1.68 | -4.34 | -2.67 | -3.86 | +nan | 383 |
| 20261225/18 | 16 | 0 | 3.94 | -3.09 | 0.85 | -1.38 | +nan | 372 |
| 20261225/19 | 16 | 8 | 3.00 | 5.14 | 8.15 | 6.31 | -0.73 | 365 |
| 20261225/20 | 16 | 4 | 2.54 | 2.88 | 5.43 | 3.87 | -0.62 | 307 |
| 20261225/21 | 16 | 2 | 5.01 | -0.07 | 4.94 | 2.97 | +1.00 | 331 |
| 20261225/22 | 16 | 13 | 2.99 | 2.98 | 5.98 | 4.28 | -1.64 | 432 |
| 20261225/22 | 13 | 4 | 0.26 | 0.65 | 0.91 | 0.76 | -0.96 | 507 |
| 20261225/23 | 13 | 28 | 3.27 | 2.88 | 6.15 | 4.01 | +0.02 | 258 |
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
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 10.86 | -0.10 | 10.76 |
| US strike on Cuba by December 31? | 11.77 | 8.04 | 19.81 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 48.60 | -20.18 | 28.42 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.66 | 1.61 | 35.27 |
| Will Jake Paul win by decision? | 6.67 | 35.69 | 42.37 |
| O/U 7.5 Rounds | 27.83 | 17.40 | 45.23 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.34 | 45.23 | 65.57 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |