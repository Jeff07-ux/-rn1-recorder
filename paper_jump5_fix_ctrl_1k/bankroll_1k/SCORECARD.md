# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 134 (115.3 h of data).
- **Reward:** $569.15 (pessimistic $245.34, optimistic $809.35).
- **Fill PnL** (marked to mid): $-446.86 on 1,068 fills, $20,565 traded.
- **Net:** $122.29, pessimistic $-201.52. That is about $25 per day (pessimistic $-42).
- **Hours with a positive net:** 77 of 134.

- **Open inventory now:** $501.46 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $114.05, pessimistic $-209.76. Inventory at liquidation $493.22 against $501.46 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +12.23% (pessimistic -20.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $88.23 (pessimistic $35.42, optimistic $121.45).
- **Fill PnL** (marked to mid): $-20.06 on 194 fills, $4,015 traded.
- **Net:** $68.17, pessimistic $15.36. That is about $79 per day (pessimistic $18).
- **Hours with a positive net:** 20 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/01 | 15 | 4 | 2.41 | -4.03 | -1.62 | -3.09 | -1.93 | 382 |
| 20261224/02 | 16 | 6 | 4.60 | -12.65 | -8.04 | -10.62 | -2.54 | 438 |
| 20261224/03 | 15 | 1 | 5.04 | -3.59 | 1.45 | -1.43 | +0.50 | 438 |
| 20261224/04 | 17 | 5 | 5.88 | -10.24 | -4.36 | -7.11 | +1.17 | 458 |
| 20261224/05 | 17 | 6 | 4.82 | -10.98 | -6.15 | -8.11 | -0.49 | 495 |
| 20261224/06 | 17 | 5 | 4.18 | 4.01 | 8.19 | 6.27 | -1.69 | 512 |
| 20261224/10 | 15 | 0 | 0.24 | 13.59 | 13.83 | 13.73 | +nan | 526 |
| 20261224/11 | 15 | 7 | 4.25 | -19.11 | -14.86 | -17.06 | -15.40 | 444 |
| 20261224/12 | 15 | 2 | 3.85 | -4.91 | -1.06 | -3.67 | +0.69 | 461 |
| 20261224/13 | 15 | 2 | 3.97 | 0.18 | 4.16 | 1.48 | -2.80 | 508 |
| 20261224/14 | 14 | 5 | 4.93 | 8.54 | 13.47 | 10.85 | -1.03 | 490 |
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
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.09 | -1.95 | 10.14 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 10.86 | -0.10 | 10.76 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 47.87 | -14.46 | 33.41 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.04 | 0.90 | 33.94 |
| Will Jake Paul win by decision? | 6.67 | 35.69 | 42.37 |
| O/U 7.5 Rounds | 27.83 | 17.40 | 45.23 |
| Will 4 Jensen Huang affairs be reported by December 31? | 18.32 | 47.64 | 65.96 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |