# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 168 (145.1 h of data).
- **Reward:** $653.72 (pessimistic $281.85, optimistic $928.89).
- **Fill PnL** (marked to mid): $-500.53 on 1,379 fills, $27,685 traded.
- **Net:** $153.19, pessimistic $-218.69. That is about $25 per day (pessimistic $-36).
- **Hours with a positive net:** 95 of 168.

- **Open inventory now:** $384.44 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $147.76, pessimistic $-224.12. Inventory at liquidation $379.01 against $384.44 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +15.32% (pessimistic -21.87%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.4 h of data).
- **Reward:** $69.97 (pessimistic $27.39, optimistic $102.98).
- **Fill PnL** (marked to mid): $-18.44 on 261 fills, $5,367 traded.
- **Net:** $51.53, pessimistic $8.95. That is about $58 per day (pessimistic $10).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/04 | 14 | 1 | 4.53 | -5.03 | -0.50 | -3.67 | +0.55 | 310 |
| 20261225/05 | 15 | 9 | 4.62 | -6.28 | -1.66 | -4.29 | -1.57 | 419 |
| 20261225/06 | 14 | 9 | 4.16 | -6.92 | -2.76 | -5.30 | -1.21 | 457 |
| 20261225/07 | 15 | 5 | 5.32 | 1.41 | 6.73 | 3.68 | -1.81 | 486 |
| 20261225/08 | 14 | 3 | 2.53 | 1.38 | 3.91 | 2.38 | +0.85 | 471 |
| 20261225/08 | 13 | 2 | 1.25 | 1.98 | 3.24 | 2.43 | +1.00 | 522 |
| 20261225/09 | 12 | 13 | 2.55 | -12.86 | -10.31 | -11.78 | -1.55 | 531 |
| 20261225/10 | 14 | 12 | 4.92 | -5.09 | -0.17 | -3.03 | -0.89 | 495 |
| 20261225/11 | 13 | 14 | 5.37 | -1.13 | 4.24 | 1.78 | -1.25 | 445 |
| 20261225/12 | 14 | 10 | 4.61 | -1.32 | 3.29 | 0.59 | -3.97 | 482 |
| 20261225/13 | 14 | 0 | 2.41 | 3.62 | 6.04 | 4.54 | +nan | 486 |
| 20261225/17 | 15 | 0 | 1.48 | -0.93 | 0.55 | -0.44 | +nan | 485 |
| 20261225/18 | 16 | 1 | 3.76 | -4.64 | -0.88 | -3.19 | -3.00 | 513 |
| 20261225/19 | 15 | 8 | 3.23 | 0.69 | 3.93 | 1.98 | -2.19 | 464 |
| 20261225/20 | 15 | 4 | 2.18 | 2.95 | 5.13 | 3.82 | -0.62 | 408 |
| 20261225/21 | 15 | 3 | 4.16 | -4.37 | -0.21 | -1.73 | +0.50 | 395 |
| 20261225/22 | 16 | 8 | 2.64 | 0.72 | 3.36 | 1.90 | -1.11 | 474 |
| 20261225/22 | 13 | 0 | 0.26 | 0.50 | 0.76 | 0.61 | +nan | 474 |
| 20261225/23 | 14 | 19 | 4.27 | 2.66 | 6.93 | 4.45 | +0.18 | 343 |
| 20261226/00 | 17 | 16 | 4.39 | -7.19 | -2.80 | -4.63 | -1.25 | 585 |
| 20261226/01 | 16 | 61 | 7.17 | 3.47 | 10.63 | 7.10 | +0.35 | 541 |
| 20261226/02 | 16 | 32 | 8.83 | -0.71 | 8.13 | 3.57 | +0.26 | 445 |
| 20261226/03 | 17 | 26 | 7.29 | -7.15 | 0.13 | -4.20 | -1.08 | 467 |
| 20261226/04 | 20 | 3 | 1.86 | 0.51 | 2.37 | 1.26 | -0.52 | 469 |
| 20261226/04 | 21 | 28 | 3.34 | -2.17 | 1.17 | -0.80 | -0.82 | 325 |
| 20261226/05 | 23 | 9 | 4.71 | -3.76 | 0.95 | -1.78 | -0.48 | 370 |
| 20261226/06 | 23 | 6 | 4.53 | 3.91 | 8.44 | 5.78 | +0.54 | 356 |
| 20261226/07 | 21 | 35 | 5.55 | -15.39 | -9.84 | -13.03 | -1.24 | 485 |
| 20261226/08 | 21 | 12 | 2.97 | -2.68 | 0.29 | -1.52 | -0.36 | 478 |
| 20261226/09 | 18 | 12 | 2.61 | 2.85 | 5.46 | 3.81 | -0.34 | 452 |
| 20261226/09 | 19 | 6 | 0.81 | 2.75 | 3.55 | 3.03 | +0.73 | 528 |
| 20261226/10 | 17 | 5 | 2.22 | -10.57 | -8.35 | -9.67 | -1.75 | 425 |
| 20261226/11 | 20 | 5 | 2.78 | 4.72 | 7.50 | 5.75 | +0.80 | 389 |
| 20261226/12 | 21 | 8 | 2.98 | -1.44 | 1.54 | -0.34 | +0.73 | 398 |
| 20261226/13 | 21 | 15 | 2.99 | 9.04 | 12.03 | 10.26 | -1.84 | 327 |
| 20261226/14 | 19 | 15 | 4.19 | 3.95 | 8.14 | 5.73 | +0.68 | 392 |
| 20261226/15 | 21 | 0 | 0.61 | -1.01 | -0.40 | -0.79 | +nan | 391 |
| 20261226/15 | 18 | 9 | 3.40 | -2.54 | 0.86 | -1.16 | -1.42 | 408 |
| 20261226/16 | 20 | 9 | 2.39 | 14.48 | 16.87 | 15.39 | -1.61 | 480 |
| 20261226/17 | 21 | 18 | 3.64 | 3.89 | 7.53 | 5.41 | -1.08 | 464 |
| 20261226/18 | 21 | 12 | 3.37 | -3.89 | -0.52 | -2.55 | -0.33 | 481 |
| 20261226/19 | 20 | 23 | 3.18 | 3.05 | 6.23 | 4.44 | +0.23 | 495 |
| 20261226/20 | 20 | 2 | 1.51 | -3.15 | -1.64 | -2.55 | +0.62 | 564 |
| 20261226/23 | 20 | 10 | 1.01 | -8.35 | -7.34 | -7.99 | -0.91 | 592 |
| 20261227/00 | 21 | 9 | 2.83 | -12.85 | -10.03 | -11.96 | -0.88 | 388 |
| 20261227/01 | 22 | 2 | 3.09 | -3.58 | -0.49 | -2.75 | -0.16 | 403 |
| 20261227/02 | 21 | 7 | 2.38 | 4.90 | 7.27 | 5.80 | +0.54 | 298 |
| 20261227/03 | 20 | 4 | 2.91 | -0.59 | 2.32 | 0.43 | -1.28 | 384 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.95 | -32.00 | -30.05 |
| Will Doumbe win by KO/TKO/DQ? | 11.95 | -32.71 | -20.76 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.45 | -28.28 | -19.83 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 4.10 | -23.92 | -19.82 |
| Will Trump veto the chip export bill? | 11.25 | -30.74 | -19.49 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.22 | -28.65 | -19.43 |
| Will Spider-Man die in Avengers: Doomsday? | 14.76 | -32.27 | -17.52 |
| Anthropic announces its own chip before 2028? | 8.28 | -25.06 | -16.78 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.23 | 14.26 | 17.49 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 45.11 | -20.02 | 25.08 |
| US strike on Cuba by December 31? | 19.39 | 8.47 | 27.86 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 11.00 | 17.10 | 28.10 |
| Will Jake Paul win by decision? | 6.91 | 44.96 | 51.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.48 | 20.39 | 51.87 |
| O/U 7.5 Rounds | 27.01 | 26.71 | 53.72 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.29 | 34.48 | 54.77 |