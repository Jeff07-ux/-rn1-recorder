# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 176 (151.2 h of data).
- **Reward:** $651.96 (pessimistic $272.43, optimistic $927.89).
- **Fill PnL** (marked to mid): $-437.96 on 1,542 fills, $30,574 traded.
- **Net:** $214.00, pessimistic $-165.53. That is about $34 per day (pessimistic $-26).
- **Hours with a positive net:** 101 of 176.

- **Open inventory now:** $502.24 across 25 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $188.84, pessimistic $-190.69. Inventory at liquidation $477.08 against $502.24 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +21.40% (pessimistic -16.55%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 24 markets with about $2,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $66.68 (pessimistic $25.44, optimistic $89.11).
- **Fill PnL** (marked to mid): $-37.67 on 249 fills, $4,548 traded.
- **Net:** $29.01, pessimistic $-12.23. That is about $34 per day (pessimistic $-14).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/22 | 17 | 19 | 2.86 | 2.29 | 5.15 | 3.48 | -0.99 | 346 |
| 20261225/22 | 15 | 2 | 0.31 | 0.15 | 0.46 | 0.27 | -1.00 | 422 |
| 20261225/23 | 16 | 20 | 4.12 | -4.40 | -0.28 | -2.74 | -0.63 | 448 |
| 20261226/00 | 18 | 18 | 5.16 | 15.31 | 20.48 | 17.85 | -0.73 | 617 |
| 20261226/01 | 17 | 28 | 5.78 | -1.87 | 3.90 | 1.38 | -0.63 | 481 |
| 20261226/02 | 18 | 32 | 7.68 | -12.53 | -4.84 | -9.11 | -0.24 | 430 |
| 20261226/03 | 19 | 24 | 6.37 | -6.54 | -0.17 | -3.98 | -0.95 | 503 |
| 20261226/04 | 20 | 4 | 1.59 | 0.74 | 2.33 | 1.24 | -0.32 | 483 |
| 20261226/04 | 21 | 31 | 3.72 | -14.69 | -10.97 | -13.13 | -1.45 | 362 |
| 20261226/05 | 23 | 18 | 6.15 | 3.08 | 9.24 | 5.71 | -0.36 | 318 |
| 20261226/06 | 23 | 12 | 4.17 | -0.05 | 4.12 | 1.54 | +0.60 | 444 |
| 20261226/07 | 21 | 38 | 5.43 | -20.69 | -15.26 | -18.42 | -2.33 | 456 |
| 20261226/08 | 22 | 13 | 2.23 | 3.41 | 5.63 | 4.27 | -1.79 | 324 |
| 20261226/09 | 21 | 11 | 2.94 | 2.38 | 5.32 | 3.54 | -0.27 | 328 |
| 20261226/09 | 22 | 4 | 1.04 | 4.36 | 5.39 | 4.74 | -0.31 | 341 |
| 20261226/10 | 22 | 6 | 3.76 | -8.22 | -4.46 | -6.69 | -0.67 | 374 |
| 20261226/11 | 23 | 5 | 3.12 | 4.61 | 7.73 | 5.77 | +0.80 | 345 |
| 20261226/12 | 24 | 6 | 2.59 | 0.31 | 2.90 | 1.32 | +1.18 | 359 |
| 20261226/13 | 24 | 12 | 3.63 | -0.16 | 3.47 | 1.33 | -1.07 | 462 |
| 20261226/14 | 22 | 13 | 3.02 | 3.11 | 6.13 | 4.22 | +0.80 | 491 |
| 20261226/15 | 22 | 0 | 0.57 | -4.00 | -3.43 | -3.78 | +nan | 487 |
| 20261226/15 | 22 | 3 | 2.58 | 1.11 | 3.69 | 2.19 | -0.60 | 512 |
| 20261226/16 | 22 | 13 | 2.11 | 12.00 | 14.11 | 12.92 | -1.41 | 508 |
| 20261226/17 | 23 | 19 | 4.41 | 7.58 | 12.00 | 9.48 | -0.62 | 399 |
| 20261226/18 | 24 | 6 | 1.98 | -13.90 | -11.91 | -13.18 | -1.33 | 411 |
| 20261226/19 | 23 | 18 | 2.30 | 7.13 | 9.43 | 8.07 | +0.15 | 499 |
| 20261226/20 | 22 | 2 | 1.16 | -1.32 | -0.16 | -0.84 | +0.23 | 533 |
| 20261226/23 | 23 | 18 | 1.51 | -7.63 | -6.12 | -7.10 | -0.20 | 552 |
| 20261227/00 | 24 | 11 | 2.46 | -10.89 | -8.43 | -10.11 | -0.57 | 277 |
| 20261227/01 | 24 | 1 | 2.60 | 6.40 | 9.00 | 7.07 | +0.50 | 289 |
| 20261227/02 | 26 | 8 | 2.56 | 4.66 | 7.22 | 5.79 | -1.48 | 257 |
| 20261227/03 | 24 | 4 | 3.18 | 0.19 | 3.37 | 1.17 | -0.77 | 279 |
| 20261227/04 | 25 | 3 | 1.39 | -3.36 | -1.97 | -2.85 | -5.12 | 248 |
| 20261227/04 | 25 | 1 | 0.86 | 0.27 | 1.13 | 0.60 | +0.50 | 244 |
| 20261227/05 | 23 | 5 | 1.81 | -2.35 | -0.54 | -1.68 | -0.91 | 244 |
| 20261227/06 | 26 | 7 | 2.72 | -4.23 | -1.50 | -3.36 | -0.05 | 319 |
| 20261227/07 | 26 | 5 | 3.54 | 0.75 | 4.29 | 2.23 | +0.15 | 407 |
| 20261227/08 | 25 | 6 | 3.69 | -10.07 | -6.38 | -8.60 | -2.13 | 366 |
| 20261227/09 | 25 | 5 | 3.71 | 8.68 | 12.39 | 10.21 | +0.14 | 367 |
| 20261227/09 | 24 | 0 | 0.13 | -0.03 | 0.11 | 0.03 | +nan | 367 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 367 |
| 20261227/10 | 24 | 20 | 3.86 | -14.88 | -11.02 | -13.16 | +0.04 | 440 |
| 20261227/11 | 23 | 22 | 3.69 | 10.01 | 13.70 | 11.49 | -1.36 | 414 |
| 20261227/12 | 23 | 21 | 4.60 | 10.44 | 15.05 | 12.22 | +0.62 | 403 |
| 20261227/13 | 25 | 25 | 5.19 | 11.05 | 16.23 | 12.75 | +0.87 | 485 |
| 20261227/14 | 25 | 25 | 5.49 | 0.07 | 5.56 | 2.14 | +0.93 | 588 |
| 20261227/15 | 23 | 17 | 5.12 | -4.63 | 0.49 | -2.41 | +1.39 | 427 |
| 20261227/15 | 24 | 19 | 3.12 | -24.04 | -20.92 | -22.71 | -0.65 | 502 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -35.88 | -34.65 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.93 | -28.28 | -24.35 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 6.69 | -26.88 | -20.19 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.42 | -23.50 | -20.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.09 | -25.64 | -17.55 |
| Will SpaceX have between 100-119 launches in 2027? | 0.83 | -16.50 | -15.67 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 6.23 | 15.58 | 21.81 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 10.70 | 13.27 | 23.97 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 39.28 | -14.63 | 24.65 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 53.54 | -3.41 | 50.13 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.50 | 17.36 | 50.86 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.62 | 59.64 | 79.26 |