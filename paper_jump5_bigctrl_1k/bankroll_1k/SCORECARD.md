# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 215 (185.6 h of data).
- **Reward:** $963.91 (pessimistic $403.01, optimistic $1,337.78).
- **Fill PnL** (marked to mid): $-603.95 on 2,375 fills, $45,646 traded.
- **Net:** $359.96, pessimistic $-200.94. That is about $47 per day (pessimistic $-26).
- **Hours with a positive net:** 127 of 215.

- **Open inventory now:** $366.70 across 21 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $350.06, pessimistic $-210.84. Inventory at liquidation $356.80 against $366.70 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +36.00% (pessimistic -20.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $127.78 (pessimistic $50.62, optimistic $180.15).
- **Fill PnL** (marked to mid): $-57.78 on 246 fills, $4,561 traded.
- **Net:** $70.01, pessimistic $-7.16. That is about $82 per day (pessimistic $-8).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/11 | 21 | 47 | 4.72 | 28.13 | 32.85 | 30.13 | +0.65 | 376 |
| 20261227/12 | 22 | 40 | 15.31 | 33.48 | 48.79 | 41.22 | -0.46 | 473 |
| 20261227/13 | 24 | 27 | 7.04 | 26.03 | 33.07 | 28.68 | +0.98 | 376 |
| 20261227/14 | 24 | 52 | 14.82 | 31.70 | 46.52 | 38.79 | -0.30 | 370 |
| 20261227/15 | 24 | 42 | 5.24 | 4.94 | 10.18 | 7.38 | -0.17 | 348 |
| 20261227/15 | 24 | 28 | 7.80 | -11.96 | -4.16 | -8.92 | +1.07 | 384 |
| 20261227/16 | 24 | 47 | 19.37 | -7.53 | 11.83 | 3.72 | -0.07 | 300 |
| 20261227/17 | 24 | 38 | 14.03 | -5.83 | 8.20 | 1.17 | -0.53 | 358 |
| 20261227/18 | 23 | 88 | 9.33 | -45.12 | -35.79 | -41.68 | -0.50 | 273 |
| 20261227/19 | 24 | 34 | 29.61 | -12.20 | 17.42 | -6.07 | -1.08 | 301 |
| 20261227/20 | 24 | 14 | 2.82 | 7.64 | 10.46 | 8.60 | -2.00 | 353 |
| 20261227/20 | 23 | 2 | 0.87 | -0.83 | 0.04 | -0.49 | +0.79 | 375 |
| 20261227/21 | 25 | 4 | 2.10 | 5.24 | 7.34 | 5.99 | +1.19 | 288 |
| 20261227/22 | 25 | 4 | 2.75 | -4.89 | -2.14 | -3.86 | -3.49 | 306 |
| 20261227/23 | 23 | 8 | 3.01 | -1.98 | 1.03 | -0.84 | -1.72 | 286 |
| 20261228/00 | 24 | 37 | 3.69 | -38.77 | -35.08 | -37.50 | -0.72 | 263 |
| 20261228/01 | 21 | 11 | 5.05 | 18.10 | 23.15 | 20.07 | +1.27 | 245 |
| 20261228/02 | 21 | 4 | 0.89 | 0.84 | 1.73 | 1.20 | -0.26 | 343 |
| 20261228/08 | 18 | 34 | 4.07 | 15.87 | 19.94 | 17.27 | -0.73 | 367 |
| 20261228/09 | 19 | 13 | 4.68 | -7.77 | -3.09 | -5.79 | -0.06 | 423 |
| 20261228/10 | 20 | 27 | 4.08 | 31.07 | 35.15 | 32.61 | -0.19 | 445 |
| 20261228/11 | 21 | 24 | 16.05 | -0.41 | 15.64 | 5.70 | +0.18 | 496 |
| 20261228/12 | 22 | 27 | 11.64 | 12.19 | 23.83 | 17.01 | -0.50 | 471 |
| 20261228/13 | 21 | 11 | 2.72 | -0.82 | 1.90 | 0.23 | -1.54 | 508 |
| 20261228/13 | 20 | 3 | 0.37 | -1.99 | -1.62 | -1.85 | -1.67 | 562 |
| 20261228/14 | 21 | 2 | 1.43 | -7.28 | -5.85 | -6.70 | +0.50 | 425 |
| 20261228/15 | 22 | 14 | 2.20 | -5.42 | -3.22 | -4.58 | -0.43 | 516 |
| 20261228/16 | 22 | 19 | 3.50 | -6.27 | -2.76 | -4.90 | -2.98 | 546 |
| 20261228/17 | 23 | 28 | 7.58 | -3.80 | 3.78 | -0.67 | -1.83 | 564 |
| 20261228/18 | 25 | 11 | 10.47 | -3.12 | 7.35 | 1.39 | -2.61 | 503 |
| 20261228/19 | 23 | 0 | 1.38 | 2.55 | 3.93 | 3.11 | +nan | 506 |
| 20261228/19 | 22 | 13 | 7.84 | 3.65 | 11.49 | 7.15 | -1.25 | 470 |
| 20261228/20 | 21 | 10 | 5.20 | 1.74 | 6.93 | 3.85 | +0.42 | 531 |
| 20261228/21 | 23 | 7 | 3.93 | -3.16 | 0.77 | -1.63 | -1.14 | 387 |
| 20261228/22 | 20 | 6 | 5.63 | 0.70 | 6.32 | 3.19 | -0.23 | 454 |
| 20261228/23 | 19 | 5 | 6.98 | 0.41 | 7.39 | 3.29 | -3.50 | 465 |
| 20261229/00 | 19 | 7 | 2.76 | -1.97 | 0.78 | -0.98 | +0.53 | 624 |
| 20261229/00 | 18 | 1 | 0.90 | 1.32 | 2.22 | 1.64 | -0.00 | 616 |
| 20261229/01 | 17 | 6 | 1.87 | -17.15 | -15.28 | -16.50 | -2.30 | 458 |
| 20261229/02 | 18 | 8 | 1.89 | 3.48 | 5.38 | 4.14 | +0.76 | 376 |
| 20261229/03 | 18 | 5 | 2.99 | 2.95 | 5.95 | 4.16 | +0.66 | 471 |
| 20261229/04 | 20 | 39 | 29.75 | -7.36 | 22.39 | 4.88 | -0.36 | 557 |
| 20261229/05 | 20 | 7 | 7.83 | -1.11 | 6.72 | 1.81 | +0.10 | 619 |
| 20261229/05 | 20 | 0 | 0.23 | 0.35 | 0.59 | 0.45 | +nan | 619 |
| 20261229/06 | 20 | 14 | 4.57 | -0.19 | 4.38 | 1.09 | -2.25 | 556 |
| 20261229/07 | 22 | 27 | 9.72 | -1.48 | 8.24 | 1.98 | -0.16 | 438 |
| 20261229/08 | 22 | 2 | 5.58 | -2.30 | 3.28 | -0.25 | -0.75 | 428 |
| 20261229/09 | 23 | 12 | 3.18 | -12.33 | -9.15 | -11.24 | -0.44 | 367 |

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
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 15.01 | 16.91 | 31.93 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 23.46 | 12.26 | 35.72 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.07 | 9.32 | 42.38 |
| O/U 7.5 Rounds | 28.67 | 17.40 | 46.07 |
| Will 4 Jensen Huang affairs be reported by December 31? | 24.12 | 27.86 | 51.98 |
| Will Jake Paul win by decision? | 7.15 | 44.96 | 52.10 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 53.07 | 69.43 | 122.51 |