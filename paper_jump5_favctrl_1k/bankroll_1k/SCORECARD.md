# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 183 (158.2 h of data).
- **Reward:** $784.54 (pessimistic $336.01, optimistic $1,079.30).
- **Fill PnL** (marked to mid): $-605.45 on 1,965 fills, $36,528 traded.
- **Net:** $179.09, pessimistic $-269.44. That is about $27 per day (pessimistic $-41).
- **Hours with a positive net:** 106 of 183.

- **Open inventory now:** $325.70 across 25 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $167.55, pessimistic $-280.98. Inventory at liquidation $314.16 against $325.70 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +17.91% (pessimistic -26.94%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 25 markets with about $2,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $133.08 (pessimistic $59.84, optimistic $157.71).
- **Fill PnL** (marked to mid): $-12.40 on 591 fills, $9,815 traded.
- **Net:** $120.68, pessimistic $47.44. That is about $137 per day (pessimistic $54).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/06 | 22 | 16 | 4.81 | 5.07 | 9.88 | 6.95 | +0.13 | 473 |
| 20261226/07 | 20 | 35 | 5.45 | -13.84 | -8.39 | -11.59 | -1.70 | 354 |
| 20261226/08 | 23 | 20 | 2.67 | -0.81 | 1.85 | 0.23 | -0.69 | 305 |
| 20261226/09 | 20 | 14 | 3.38 | 6.73 | 10.10 | 8.00 | -0.08 | 308 |
| 20261226/09 | 21 | 5 | 0.86 | 6.07 | 6.93 | 6.40 | +0.75 | 310 |
| 20261226/10 | 21 | 11 | 3.64 | -9.69 | -6.04 | -8.09 | -2.07 | 398 |
| 20261226/11 | 22 | 9 | 3.35 | 2.85 | 6.19 | 4.04 | -0.64 | 454 |
| 20261226/12 | 22 | 12 | 2.71 | -50.52 | -47.80 | -49.45 | -0.25 | 405 |
| 20261226/13 | 22 | 14 | 3.20 | 6.01 | 9.22 | 7.37 | -2.28 | 421 |
| 20261226/14 | 22 | 21 | 3.07 | 0.38 | 3.45 | 1.71 | -0.34 | 352 |
| 20261226/15 | 21 | 0 | 0.57 | -1.31 | -0.74 | -1.09 | +nan | 350 |
| 20261226/15 | 21 | 3 | 2.39 | 0.89 | 3.27 | 1.86 | -0.60 | 375 |
| 20261226/16 | 23 | 15 | 2.76 | 17.01 | 19.78 | 18.14 | -1.80 | 349 |
| 20261226/17 | 25 | 22 | 4.49 | 7.54 | 12.03 | 9.56 | -0.52 | 480 |
| 20261226/18 | 24 | 18 | 2.75 | -1.80 | 0.95 | -0.59 | -0.14 | 473 |
| 20261226/19 | 23 | 21 | 4.65 | 12.21 | 16.86 | 14.72 | +0.20 | 446 |
| 20261226/20 | 23 | 1 | 1.00 | 0.97 | 1.97 | 1.41 | +0.00 | 415 |
| 20261226/23 | 24 | 4 | 1.11 | -3.48 | -2.36 | -3.01 | +0.23 | 474 |
| 20261227/00 | 25 | 10 | 1.67 | -3.93 | -2.26 | -3.34 | -1.94 | 470 |
| 20261227/01 | 24 | 1 | 2.18 | -0.83 | 1.34 | -0.30 | +0.50 | 467 |
| 20261227/02 | 25 | 4 | 1.80 | -8.87 | -7.07 | -8.18 | -1.52 | 477 |
| 20261227/03 | 24 | 8 | 2.58 | 6.28 | 8.85 | 7.21 | -0.47 | 359 |
| 20261227/04 | 24 | 3 | 1.31 | 2.43 | 3.74 | 2.95 | +0.50 | 398 |
| 20261227/04 | 25 | 1 | 0.68 | 0.99 | 1.67 | 1.23 | +0.50 | 395 |
| 20261227/05 | 24 | 9 | 2.54 | -5.86 | -3.31 | -4.84 | +0.40 | 396 |
| 20261227/06 | 26 | 1 | 1.87 | 0.42 | 2.29 | 0.97 | +1.00 | 371 |
| 20261227/07 | 26 | 4 | 2.05 | 1.73 | 3.78 | 2.60 | +2.15 | 432 |
| 20261227/08 | 25 | 4 | 3.20 | -1.23 | 1.97 | 0.29 | -2.40 | 399 |
| 20261227/09 | 25 | 4 | 2.76 | -2.83 | -0.06 | -1.63 | -1.30 | 459 |
| 20261227/09 | 23 | 0 | 0.10 | -0.03 | 0.08 | 0.02 | +nan | 458 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 458 |
| 20261227/10 | 23 | 36 | 3.96 | 4.48 | 8.44 | 6.44 | -1.59 | 350 |
| 20261227/11 | 24 | 43 | 3.83 | 25.74 | 29.57 | 27.44 | +0.88 | 357 |
| 20261227/12 | 24 | 28 | 13.03 | 7.59 | 20.62 | 14.27 | +0.03 | 371 |
| 20261227/13 | 27 | 39 | 8.42 | -1.56 | 6.85 | 1.32 | +0.67 | 352 |
| 20261227/14 | 26 | 74 | 16.22 | 23.81 | 40.03 | 32.35 | -0.23 | 367 |
| 20261227/15 | 26 | 44 | 4.76 | 4.88 | 9.64 | 7.13 | +0.07 | 438 |
| 20261227/15 | 25 | 61 | 5.12 | -34.41 | -29.28 | -32.13 | +0.19 | 259 |
| 20261227/16 | 27 | 34 | 13.80 | -15.83 | -2.03 | -8.59 | +1.02 | 344 |
| 20261227/17 | 27 | 48 | 14.49 | 26.06 | 40.56 | 33.46 | -0.87 | 295 |
| 20261227/18 | 27 | 65 | 10.80 | -64.13 | -53.33 | -59.20 | +0.58 | 289 |
| 20261227/19 | 27 | 28 | 13.26 | 3.24 | 16.50 | 7.18 | -1.26 | 369 |
| 20261227/20 | 27 | 11 | 2.03 | 4.58 | 6.61 | 5.33 | -1.09 | 380 |
| 20261227/20 | 26 | 2 | 0.71 | 0.64 | 1.35 | 0.93 | +0.79 | 376 |
| 20261227/21 | 28 | 7 | 3.13 | 11.81 | 14.94 | 13.01 | +1.11 | 301 |
| 20261227/22 | 27 | 8 | 3.02 | -4.88 | -1.86 | -3.82 | -2.45 | 396 |
| 20261227/23 | 27 | 17 | 1.98 | 10.48 | 12.46 | 11.27 | -0.68 | 467 |
| 20261228/00 | 25 | 24 | 2.01 | -7.13 | -5.12 | -6.36 | -1.19 | 326 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.33 | -32.00 | -28.67 |
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.25 | -28.40 | -24.15 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.27 | -28.28 | -24.01 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.80 | -28.65 | -19.85 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 6.60 | -25.54 | -18.94 |
| Will Trump veto the chip export bill? | 13.63 | -27.03 | -13.40 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.43 | -20.35 | -12.92 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 43.46 | -21.49 | 21.97 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 39.47 | -15.38 | 24.09 |
| Will Paul vs. Doumbe go the distance? | 8.84 | 18.14 | 26.98 |
| US x Cuba military clash in 2026? | 9.52 | 24.42 | 33.94 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 34.12 | 0.80 | 34.91 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.93 | 19.85 | 39.77 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.63 | 21.18 | 41.81 |
| O/U 7.5 Rounds | 25.72 | 17.75 | 43.47 |