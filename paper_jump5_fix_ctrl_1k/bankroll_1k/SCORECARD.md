# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 194 (167.4 h of data).
- **Reward:** $798.30 (pessimistic $337.10, optimistic $1,122.36).
- **Fill PnL** (marked to mid): $-420.87 on 2,013 fills, $38,136 traded.
- **Net:** $377.43, pessimistic $-83.77. That is about $54 per day (pessimistic $-12).
- **Hours with a positive net:** 121 of 194.

- **Open inventory now:** $447.83 across 21 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $359.74, pessimistic $-101.46. Inventory at liquidation $430.14 against $447.83 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +37.74% (pessimistic -8.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $124.06 (pessimistic $48.84, optimistic $160.27).
- **Fill PnL** (marked to mid): $27.46 on 537 fills, $9,700 traded.
- **Net:** $151.52, pessimistic $76.31. That is about $171 per day (pessimistic $86).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/12 | 21 | 7 | 2.35 | -7.94 | -5.60 | -7.10 | +0.75 | 307 |
| 20261226/13 | 21 | 18 | 4.30 | -3.87 | 0.42 | -2.16 | -1.66 | 283 |
| 20261226/14 | 20 | 21 | 4.30 | 2.49 | 6.79 | 4.23 | -0.30 | 284 |
| 20261226/15 | 21 | 0 | 0.92 | 0.48 | 1.40 | 0.80 | +nan | 285 |
| 20261226/15 | 19 | 10 | 4.19 | -5.33 | -1.14 | -3.69 | -1.43 | 428 |
| 20261226/16 | 20 | 11 | 2.41 | 10.41 | 12.83 | 11.37 | -1.42 | 369 |
| 20261226/17 | 22 | 19 | 2.84 | 6.13 | 8.97 | 7.27 | -0.46 | 502 |
| 20261226/18 | 20 | 15 | 2.30 | 0.58 | 2.88 | 1.55 | -0.22 | 452 |
| 20261226/19 | 20 | 37 | 4.21 | 9.74 | 13.94 | 11.94 | -0.39 | 389 |
| 20261226/20 | 21 | 2 | 1.26 | -0.50 | 0.75 | 0.02 | +0.57 | 466 |
| 20261226/23 | 21 | 9 | 1.19 | -10.09 | -8.91 | -9.64 | +0.10 | 479 |
| 20261227/00 | 22 | 8 | 1.84 | -0.56 | 1.27 | 0.05 | -1.04 | 410 |
| 20261227/01 | 22 | 5 | 2.89 | 5.03 | 7.92 | 5.80 | -0.24 | 410 |
| 20261227/02 | 22 | 4 | 1.61 | 5.45 | 7.06 | 6.04 | +0.86 | 344 |
| 20261227/03 | 20 | 4 | 2.35 | 0.72 | 3.06 | 1.42 | -0.57 | 328 |
| 20261227/04 | 22 | 1 | 1.81 | 1.14 | 2.95 | 1.85 | +0.50 | 320 |
| 20261227/04 | 22 | 1 | 1.20 | 0.19 | 1.39 | 0.78 | +0.50 | 317 |
| 20261227/05 | 20 | 13 | 2.52 | -10.83 | -8.31 | -9.83 | -0.94 | 386 |
| 20261227/06 | 23 | 5 | 1.94 | 4.16 | 6.09 | 4.92 | -0.50 | 408 |
| 20261227/07 | 22 | 5 | 2.10 | 1.19 | 3.28 | 2.07 | +0.15 | 469 |
| 20261227/08 | 22 | 5 | 3.18 | -3.92 | -0.74 | -2.59 | -0.95 | 451 |
| 20261227/09 | 21 | 6 | 4.01 | 0.48 | 4.49 | 2.16 | -0.43 | 369 |
| 20261227/09 | 21 | 0 | 0.10 | -0.03 | 0.07 | 0.02 | +nan | 369 |
| 20261227/10 | 0 | 0 | 0.00 | -0.10 | -0.10 | -0.10 | +nan | 364 |
| 20261227/10 | 21 | 37 | 4.78 | -9.23 | -4.45 | -6.87 | -0.83 | 474 |
| 20261227/11 | 20 | 40 | 3.91 | 31.10 | 35.01 | 32.73 | +0.80 | 442 |
| 20261227/12 | 20 | 46 | 7.69 | 0.45 | 8.14 | 4.46 | -0.14 | 493 |
| 20261227/13 | 22 | 42 | 6.01 | -6.30 | -0.28 | -4.31 | +0.24 | 380 |
| 20261227/14 | 24 | 46 | 5.38 | 15.90 | 21.28 | 18.11 | +0.28 | 347 |
| 20261227/15 | 24 | 14 | 2.06 | -5.25 | -3.19 | -4.49 | +0.38 | 427 |
| 20261227/15 | 23 | 17 | 4.29 | -17.51 | -13.22 | -15.89 | +0.04 | 390 |
| 20261227/16 | 24 | 13 | 6.99 | -13.12 | -6.13 | -9.31 | +0.91 | 428 |
| 20261227/17 | 24 | 33 | 7.41 | 6.32 | 13.74 | 9.09 | -0.71 | 316 |
| 20261227/18 | 24 | 36 | 9.14 | -31.76 | -22.62 | -28.23 | +1.36 | 377 |
| 20261227/19 | 23 | 24 | 6.66 | -2.64 | 4.02 | -0.95 | -1.14 | 413 |
| 20261227/20 | 23 | 11 | 2.10 | 5.84 | 7.94 | 6.62 | -2.50 | 425 |
| 20261227/20 | 22 | 2 | 0.66 | 1.91 | 2.57 | 2.17 | +0.79 | 439 |
| 20261227/21 | 24 | 5 | 4.02 | 10.42 | 14.44 | 11.83 | +1.09 | 364 |
| 20261227/22 | 23 | 4 | 2.73 | -0.43 | 2.30 | 0.40 | +0.19 | 381 |
| 20261227/23 | 23 | 16 | 1.87 | 11.27 | 13.14 | 11.94 | -0.86 | 413 |
| 20261228/00 | 22 | 29 | 3.03 | -22.87 | -19.84 | -21.80 | -0.95 | 311 |
| 20261228/01 | 21 | 10 | 3.90 | 16.10 | 20.00 | 17.62 | +1.19 | 322 |
| 20261228/02 | 21 | 2 | 0.63 | -0.01 | 0.62 | 0.24 | -1.50 | 317 |
| 20261228/08 | 18 | 27 | 5.26 | -0.12 | 5.14 | 1.64 | -1.31 | 332 |
| 20261228/09 | 18 | 16 | 4.34 | -0.58 | 3.76 | 1.11 | -0.08 | 393 |
| 20261228/10 | 20 | 20 | 6.20 | 16.26 | 22.46 | 18.72 | +0.43 | 483 |
| 20261228/11 | 21 | 17 | 13.55 | 0.39 | 13.94 | 5.36 | -0.17 | 478 |
| 20261228/12 | 21 | 30 | 11.45 | 21.31 | 32.76 | 26.12 | -0.24 | 448 |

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
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 12.82 | 14.36 | 27.18 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 48.60 | -20.18 | 28.42 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 35.48 | 3.47 | 38.96 |
| Will Jake Paul win by decision? | 6.67 | 35.69 | 42.37 |
| O/U 7.5 Rounds | 27.83 | 17.40 | 45.23 |
| Will 4 Jensen Huang affairs be reported by December 31? | 23.43 | 31.24 | 54.68 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.46 | 44.16 | 63.61 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |