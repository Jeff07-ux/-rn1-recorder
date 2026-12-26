# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 148 (127.4 h of data).
- **Reward:** $601.87 (pessimistic $262.04, optimistic $855.42).
- **Fill PnL** (marked to mid): $-499.50 on 1,196 fills, $23,673 traded.
- **Net:** $102.38, pessimistic $-237.46. That is about $19 per day (pessimistic $-45).
- **Hours with a positive net:** 82 of 148.

- **Open inventory now:** $484.87 across 21 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $91.17, pessimistic $-248.67. Inventory at liquidation $473.66 against $484.87 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +10.24% (pessimistic -23.75%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $93.29 (pessimistic $41.88, optimistic $134.99).
- **Fill PnL** (marked to mid): $-44.30 on 313 fills, $5,655 traded.
- **Net:** $48.99, pessimistic $-2.42. That is about $56 per day (pessimistic $-3).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/11 | 18 | 7 | 3.69 | -21.08 | -17.40 | -19.24 | -15.40 | 491 |
| 20261224/12 | 16 | 8 | 3.16 | -8.44 | -5.28 | -7.35 | -2.40 | 483 |
| 20261224/13 | 17 | 0 | 3.39 | -2.39 | 0.99 | -1.35 | +nan | 481 |
| 20261224/14 | 17 | 5 | 3.95 | 7.59 | 11.54 | 9.29 | -1.03 | 493 |
| 20261224/15 | 17 | 10 | 3.77 | -5.60 | -1.83 | -3.84 | -1.59 | 527 |
| 20261224/16 | 15 | 3 | 1.12 | -40.17 | -39.05 | -39.72 | +1.07 | 443 |
| 20261224/16 | 17 | 7 | 2.33 | -10.36 | -8.03 | -9.17 | -2.51 | 619 |
| 20261224/17 | 17 | 16 | 3.30 | 3.82 | 7.12 | 5.12 | +0.04 | 407 |
| 20261224/18 | 19 | 7 | 4.72 | -3.35 | 1.37 | -1.47 | +0.88 | 373 |
| 20261224/19 | 16 | 2 | 3.42 | -7.83 | -4.41 | -6.45 | -5.15 | 422 |
| 20261224/20 | 18 | 16 | 3.90 | -9.61 | -5.71 | -7.89 | -0.69 | 487 |
| 20261224/21 | 17 | 4 | 3.01 | 3.67 | 6.68 | 4.96 | -0.17 | 551 |
| 20261224/21 | 17 | 0 | 0.57 | -3.85 | -3.28 | -3.58 | +nan | 547 |
| 20261224/22 | 19 | 19 | 3.45 | 26.41 | 29.87 | 27.92 | -3.75 | 492 |
| 20261224/23 | 17 | 8 | 3.69 | -14.62 | -10.93 | -12.97 | -3.57 | 542 |
| 20261225/00 | 14 | 1 | 2.49 | 26.32 | 28.81 | 27.42 | -2.50 | 528 |
| 20261225/01 | 13 | 21 | 2.94 | -0.12 | 2.82 | 1.03 | -2.67 | 427 |
| 20261225/02 | 15 | 8 | 2.87 | -3.80 | -0.93 | -2.66 | -1.08 | 451 |
| 20261225/03 | 13 | 0 | 1.37 | -0.25 | 1.12 | 0.28 | +nan | 351 |
| 20261225/03 | 14 | 0 | 3.63 | 1.17 | 4.81 | 2.38 | +nan | 319 |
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
| Anthropic announces its own chip before 2028? | 8.10 | -25.06 | -16.97 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 7.71 | 4.51 | 12.22 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.23 | 14.26 | 17.49 |
| US strike on Cuba by December 31? | 9.90 | 14.84 | 24.74 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 43.96 | -18.11 | 25.85 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 30.65 | 19.05 | 49.70 |
| Will Jake Paul win by decision? | 6.91 | 44.96 | 51.86 |
| O/U 7.5 Rounds | 27.01 | 26.71 | 53.72 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.23 | 36.11 | 55.34 |