# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 188 (162.3 h of data).
- **Reward:** $766.08 (pessimistic $324.49, optimistic $1,053.59).
- **Fill PnL** (marked to mid): $-548.29 on 1,814 fills, $34,982 traded.
- **Net:** $217.79, pessimistic $-223.80. That is about $32 per day (pessimistic $-33).
- **Hours with a positive net:** 107 of 188.

- **Open inventory now:** $258.33 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $199.66, pessimistic $-241.93. Inventory at liquidation $240.20 against $258.33 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +21.78% (pessimistic -22.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $123.57 (pessimistic $46.29, optimistic $138.63).
- **Fill PnL** (marked to mid): $-59.89 on 457 fills, $7,855 traded.
- **Net:** $63.68, pessimistic $-13.59. That is about $72 per day (pessimistic $-15).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261227/04 | 21 | 2 | 1.16 | -0.03 | 1.13 | 0.41 | +0.50 | 331 |
| 20261227/04 | 21 | 0 | 0.88 | 0.71 | 1.58 | 1.05 | +nan | 332 |
| 20261227/05 | 19 | 7 | 2.59 | -6.37 | -3.78 | -5.32 | -0.43 | 313 |
| 20261227/06 | 22 | 4 | 1.70 | 2.81 | 4.51 | 3.28 | -1.43 | 274 |
| 20261227/07 | 23 | 4 | 2.87 | -1.92 | 0.95 | -0.65 | +0.16 | 362 |
| 20261227/08 | 22 | 4 | 3.95 | -9.28 | -5.33 | -7.58 | -2.40 | 321 |
| 20261227/09 | 21 | 5 | 3.79 | 0.83 | 4.61 | 2.44 | -0.56 | 341 |
| 20261227/09 | 20 | 0 | 0.13 | -0.03 | 0.10 | 0.02 | +nan | 341 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 341 |
| 20261227/10 | 20 | 36 | 5.40 | -17.67 | -12.27 | -14.85 | -1.00 | 433 |
| 20261227/11 | 19 | 38 | 3.76 | 14.05 | 17.81 | 15.59 | -0.62 | 450 |
| 20261227/12 | 19 | 43 | 6.51 | 12.71 | 19.21 | 15.85 | +0.41 | 485 |
| 20261227/13 | 21 | 61 | 5.92 | 4.45 | 10.38 | 6.64 | +0.18 | 392 |
| 20261227/14 | 23 | 40 | 7.74 | 44.60 | 52.34 | 47.89 | +0.08 | 485 |
| 20261227/15 | 22 | 39 | 2.32 | -19.89 | -17.57 | -18.99 | -0.15 | 410 |
| 20261227/15 | 22 | 18 | 5.48 | -34.18 | -28.70 | -32.03 | +0.85 | 412 |
| 20261227/16 | 22 | 19 | 11.22 | 19.74 | 30.96 | 26.39 | -1.93 | 375 |
| 20261227/17 | 23 | 31 | 10.25 | 13.88 | 24.12 | 17.95 | -0.75 | 273 |
| 20261227/18 | 23 | 41 | 5.64 | -32.52 | -26.88 | -30.28 | +0.39 | 244 |
| 20261227/19 | 22 | 43 | 31.07 | -39.65 | -8.58 | -32.93 | -1.76 | 258 |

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
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 6.34 | -20.01 | -13.67 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 45.11 | -20.02 | 25.08 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.29 | 9.99 | 26.28 |
| US strike on Cuba by December 31? | 26.10 | 1.65 | 27.75 |
| Will Jake Paul win by decision? | 6.91 | 44.96 | 51.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.90 | 21.13 | 53.03 |
| O/U 7.5 Rounds | 27.01 | 26.71 | 53.72 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 51.04 | 4.02 | 55.07 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.28 | 37.30 | 58.58 |