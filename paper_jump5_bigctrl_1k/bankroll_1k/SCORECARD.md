# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 154 (132.9 h of data).
- **Reward:** $612.23 (pessimistic $261.43, optimistic $883.43).
- **Fill PnL** (marked to mid): $-617.80 on 1,382 fills, $27,785 traded.
- **Net:** $-5.57, pessimistic $-356.37. That is about $-1 per day (pessimistic $-64).
- **Hours with a positive net:** 82 of 154.

- **Open inventory now:** $354.22 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-10.55, pessimistic $-361.35. Inventory at liquidation $349.24 against $354.22 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.56% (pessimistic -35.64%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 25 markets with about $2,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $85.76 (pessimistic $35.73, optimistic $130.11).
- **Fill PnL** (marked to mid): $-0.77 on 375 fills, $7,122 traded.
- **Net:** $84.99, pessimistic $34.96. That is about $98 per day (pessimistic $40).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/02 | 16 | 5 | 3.56 | -6.61 | -3.06 | -5.18 | -6.00 | 382 |
| 20261225/03 | 15 | 0 | 1.80 | -1.28 | 0.52 | -0.72 | +nan | 281 |
| 20261225/03 | 15 | 0 | 3.52 | 9.09 | 12.62 | 10.21 | +nan | 257 |
| 20261225/04 | 15 | 6 | 4.00 | -16.35 | -12.36 | -15.08 | -5.31 | 264 |
| 20261225/05 | 16 | 10 | 4.15 | -13.85 | -9.70 | -12.19 | -1.80 | 402 |
| 20261225/06 | 15 | 7 | 3.72 | -4.27 | -0.55 | -2.72 | -1.06 | 460 |
| 20261225/07 | 17 | 3 | 5.48 | 6.13 | 11.61 | 8.42 | -2.24 | 490 |
| 20261225/08 | 14 | 3 | 2.10 | -7.06 | -4.96 | -6.33 | +1.00 | 466 |
| 20261225/08 | 13 | 2 | 1.06 | 2.52 | 3.57 | 2.90 | +1.00 | 444 |
| 20261225/09 | 13 | 3 | 2.36 | -13.55 | -11.19 | -12.59 | -5.10 | 346 |
| 20261225/10 | 15 | 2 | 4.44 | -1.80 | 2.64 | 0.00 | -2.75 | 367 |
| 20261225/11 | 14 | 1 | 6.38 | -0.03 | 6.34 | 3.02 | -2.00 | 359 |
| 20261225/12 | 14 | 5 | 3.71 | 2.62 | 6.34 | 4.12 | -4.41 | 408 |
| 20261225/13 | 14 | 0 | 3.42 | 2.27 | 5.69 | 3.65 | +nan | 410 |
| 20261225/17 | 14 | 0 | 1.75 | -7.20 | -5.45 | -6.58 | +nan | 403 |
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
| US x Cuba military clash in 2026? | 6.35 | 15.43 | 21.78 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 12.66 | 18.96 | 31.62 |
| US strike on Cuba by December 31? | 19.40 | 15.30 | 34.70 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.66 | 10.10 | 41.77 |
| O/U 7.5 Rounds | 28.67 | 17.40 | 46.07 |
| Will Jake Paul win by decision? | 7.15 | 44.96 | 52.10 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.87 | 42.18 | 62.05 |