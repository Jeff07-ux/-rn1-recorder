# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 169 (146.0 h of data).
- **Reward:** $664.48 (pessimistic $284.62, optimistic $950.46).
- **Fill PnL** (marked to mid): $-561.68 on 1,553 fills, $30,835 traded.
- **Net:** $102.79, pessimistic $-277.07. That is about $17 per day (pessimistic $-46).
- **Hours with a positive net:** 92 of 169.

- **Open inventory now:** $473.26 across 21 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $86.29, pessimistic $-293.57. Inventory at liquidation $456.76 against $473.26 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +10.28% (pessimistic -27.71%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $76.33 (pessimistic $33.13, optimistic $103.78).
- **Fill PnL** (marked to mid): $65.60 on 258 fills, $4,613 traded.
- **Net:** $141.93, pessimistic $98.73. That is about $165 per day (pessimistic $114).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/18 | 15 | 0 | 5.49 | -4.86 | 0.63 | -2.59 | +nan | 391 |
| 20261225/19 | 16 | 2 | 3.01 | 0.66 | 3.67 | 1.82 | -1.01 | 375 |
| 20261225/20 | 16 | 6 | 3.53 | -0.75 | 2.78 | 0.80 | +0.32 | 400 |
| 20261225/21 | 15 | 2 | 4.49 | -27.74 | -23.25 | -24.99 | -8.75 | 423 |
| 20261225/22 | 15 | 1 | 2.62 | -4.32 | -1.70 | -3.22 | +1.50 | 482 |
| 20261225/22 | 14 | 7 | 0.71 | -1.37 | -0.66 | -1.10 | +0.62 | 518 |
| 20261225/23 | 13 | 15 | 2.75 | 0.25 | 3.00 | 1.21 | -0.31 | 311 |
| 20261226/00 | 18 | 37 | 5.50 | 1.87 | 7.37 | 4.11 | -1.48 | 484 |
| 20261226/01 | 15 | 53 | 6.52 | 7.72 | 14.24 | 11.18 | +0.18 | 531 |
| 20261226/02 | 15 | 31 | 9.05 | -6.13 | 2.92 | -1.68 | +0.06 | 345 |
| 20261226/03 | 16 | 27 | 5.85 | -0.12 | 5.73 | 2.21 | -0.27 | 572 |
| 20261226/04 | 18 | 6 | 1.50 | 1.69 | 3.19 | 2.18 | -0.20 | 384 |
| 20261226/04 | 20 | 28 | 4.51 | -13.31 | -8.80 | -11.36 | -1.50 | 458 |
| 20261226/05 | 20 | 15 | 6.54 | 3.77 | 10.32 | 6.57 | -0.46 | 347 |
| 20261226/06 | 21 | 9 | 3.85 | 2.11 | 5.96 | 3.59 | +0.65 | 465 |
| 20261226/07 | 19 | 37 | 6.42 | -13.77 | -7.35 | -11.09 | -1.20 | 374 |
| 20261226/08 | 21 | 21 | 4.51 | 4.29 | 8.80 | 6.07 | -0.43 | 281 |
| 20261226/09 | 19 | 15 | 3.06 | 6.55 | 9.60 | 7.68 | -0.07 | 324 |
| 20261226/09 | 20 | 7 | 1.02 | 1.88 | 2.90 | 2.26 | +0.47 | 426 |
| 20261226/10 | 19 | 13 | 2.56 | -16.65 | -14.09 | -15.55 | -1.53 | 487 |
| 20261226/11 | 20 | 4 | 2.49 | 11.77 | 14.26 | 12.69 | +0.64 | 418 |
| 20261226/12 | 21 | 7 | 1.96 | -6.18 | -4.22 | -5.44 | -0.85 | 435 |
| 20261226/13 | 21 | 53 | 4.18 | 9.79 | 13.97 | 11.63 | -1.29 | 305 |
| 20261226/14 | 20 | 15 | 4.19 | 4.04 | 8.23 | 5.79 | +0.64 | 310 |
| 20261226/15 | 20 | 0 | 0.81 | -6.83 | -6.01 | -6.54 | +nan | 303 |
| 20261226/15 | 19 | 2 | 3.07 | -3.18 | -0.11 | -1.94 | -1.44 | 286 |
| 20261226/16 | 23 | 15 | 3.53 | 13.41 | 16.95 | 14.78 | -1.76 | 408 |
| 20261226/17 | 23 | 25 | 4.82 | 8.98 | 13.80 | 11.06 | -0.39 | 432 |
| 20261226/18 | 23 | 7 | 2.61 | -0.13 | 2.47 | 0.88 | -0.18 | 461 |
| 20261226/19 | 22 | 18 | 4.00 | 9.42 | 13.42 | 11.39 | +0.12 | 373 |
| 20261226/20 | 23 | 3 | 1.43 | -2.55 | -1.12 | -1.98 | +0.46 | 455 |
| 20261226/23 | 24 | 4 | 1.20 | -8.22 | -7.02 | -7.74 | -0.01 | 499 |
| 20261227/00 | 25 | 13 | 2.61 | -1.41 | 1.19 | -0.50 | -1.76 | 354 |
| 20261227/01 | 24 | 1 | 2.81 | -2.98 | -0.17 | -2.24 | -0.45 | 384 |
| 20261227/02 | 25 | 8 | 2.40 | 5.28 | 7.68 | 6.37 | +0.23 | 310 |
| 20261227/03 | 21 | 5 | 3.11 | 1.30 | 4.41 | 2.36 | +0.04 | 322 |
| 20261227/04 | 22 | 0 | 1.02 | -1.97 | -0.95 | -1.57 | +nan | 282 |
| 20261227/04 | 22 | 0 | 0.89 | -0.10 | 0.79 | 0.23 | +nan | 282 |
| 20261227/05 | 22 | 8 | 2.72 | -3.95 | -1.24 | -2.84 | -0.56 | 310 |
| 20261227/06 | 24 | 4 | 2.27 | 2.14 | 4.41 | 2.88 | -1.36 | 298 |
| 20261227/07 | 25 | 4 | 3.24 | -1.99 | 1.25 | -0.58 | +0.16 | 386 |
| 20261227/08 | 24 | 6 | 4.44 | -6.57 | -2.13 | -4.61 | -2.18 | 359 |
| 20261227/09 | 23 | 6 | 4.10 | 3.74 | 7.84 | 5.62 | -0.52 | 334 |
| 20261227/09 | 22 | 0 | 0.16 | -0.03 | 0.13 | 0.05 | +nan | 334 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 334 |
| 20261227/10 | 22 | 42 | 5.05 | -0.37 | 4.68 | 2.27 | -0.74 | 437 |
| 20261227/11 | 21 | 47 | 4.72 | 28.13 | 32.85 | 30.13 | +0.65 | 376 |
| 20261227/12 | 22 | 40 | 15.31 | 33.48 | 48.79 | 41.22 | -0.46 | 473 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 14.20 | -47.90 | -33.70 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.07 | -47.33 | -31.26 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.58 | -38.05 | -25.47 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.68 | -28.40 | -23.72 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.94 | -23.50 | -21.56 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.05 | -30.27 | -20.21 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.85 | -23.94 | -20.09 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.20 | -28.65 | -19.45 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 4.71 | 30.59 | 35.30 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |
| US strike on Cuba by December 31? | 25.84 | 11.94 | 37.78 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 16.17 | 23.23 | 39.40 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.90 | 12.52 | 44.42 |
| O/U 7.5 Rounds | 28.67 | 17.40 | 46.07 |
| Will Jake Paul win by decision? | 7.15 | 44.96 | 52.10 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.68 | 40.68 | 61.36 |