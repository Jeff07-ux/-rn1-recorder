# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 253 (217.4 h of data).
- **Reward:** $973.98 (pessimistic $398.19, optimistic $1,382.22).
- **Fill PnL** (marked to mid): $-564.30 on 2,367 fills, $45,940 traded.
- **Net:** $409.68, pessimistic $-166.11. That is about $45 per day (pessimistic $-18).
- **Hours with a positive net:** 153 of 253.

- **Open inventory now:** $376.83 across 27 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $387.97, pessimistic $-187.82. Inventory at liquidation $355.12 against $376.83 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +40.97% (pessimistic -16.61%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $76.26 (pessimistic $28.78, optimistic $106.33).
- **Fill PnL** (marked to mid): $-63.37 on 180 fills, $3,708 traded.
- **Net:** $12.89, pessimistic $-34.59. That is about $15 per day (pessimistic $-41).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/23 | 19 | 5 | 6.11 | -0.20 | 5.91 | 2.29 | -3.50 | 314 |
| 20261229/00 | 20 | 8 | 4.73 | -2.03 | 2.70 | -0.24 | +0.54 | 477 |
| 20261229/00 | 20 | 1 | 1.21 | 1.71 | 2.92 | 2.15 | -0.00 | 469 |
| 20261229/01 | 19 | 7 | 2.14 | -14.88 | -12.74 | -14.19 | -2.98 | 440 |
| 20261229/02 | 18 | 8 | 3.93 | 2.66 | 6.59 | 4.14 | +1.07 | 306 |
| 20261229/03 | 18 | 1 | 3.21 | 2.79 | 6.00 | 4.04 | +1.50 | 373 |
| 20261229/04 | 19 | 24 | 23.43 | -3.41 | 20.02 | 6.46 | -0.39 | 496 |
| 20261229/05 | 18 | 6 | 12.02 | -10.84 | 1.18 | -6.44 | +0.40 | 517 |
| 20261229/05 | 19 | 0 | 0.41 | 0.09 | 0.50 | 0.26 | +nan | 517 |
| 20261229/06 | 18 | 2 | 5.82 | -3.89 | 1.93 | -2.16 | +0.35 | 511 |
| 20261229/07 | 19 | 33 | 8.81 | 4.76 | 13.57 | 7.81 | -0.35 | 299 |
| 20261229/08 | 21 | 0 | 5.97 | -5.49 | 0.49 | -3.33 | +nan | 294 |
| 20261229/09 | 21 | 9 | 2.06 | -8.02 | -5.96 | -7.29 | -0.48 | 348 |
| 20261229/10 | 23 | 2 | 3.63 | -4.47 | -0.84 | -3.14 | -1.00 | 467 |
| 20261229/11 | 22 | 1 | 1.06 | -2.63 | -1.57 | -2.25 | -1.00 | 477 |
| 20261229/18 | 16 | 11 | 1.31 | 4.30 | 5.61 | 4.75 | +0.63 | 597 |
| 20261229/19 | 18 | 2 | 2.28 | -12.02 | -9.74 | -11.21 | -0.06 | 378 |
| 20261229/20 | 21 | 4 | 3.35 | -5.95 | -2.60 | -4.64 | +0.05 | 320 |
| 20261229/21 | 21 | 2 | 2.77 | -4.39 | -1.62 | -3.28 | -4.00 | 339 |
| 20261229/22 | 19 | 2 | 3.19 | 0.96 | 4.15 | 2.15 | +1.50 | 343 |
| 20261229/23 | 20 | 5 | 1.19 | 0.11 | 1.31 | 0.59 | -0.29 | 392 |
| 20261229/23 | 20 | 1 | 1.45 | 0.54 | 1.99 | 1.08 | +0.50 | 321 |
| 20261230/00 | 20 | 3 | 3.45 | -17.91 | -14.46 | -16.44 | -2.98 | 316 |
| 20261230/01 | 20 | 11 | 3.34 | 0.41 | 3.74 | 1.58 | -0.26 | 412 |
| 20261230/02 | 19 | 6 | 2.76 | 1.21 | 3.97 | 2.13 | -0.56 | 380 |
| 20261230/03 | 20 | 5 | 5.43 | 2.42 | 7.84 | 4.28 | -0.10 | 355 |
| 20261230/04 | 21 | 12 | 4.67 | 3.06 | 7.73 | 4.86 | -1.26 | 399 |
| 20261230/04 | 21 | 0 | 0.17 | 0.00 | 0.17 | 0.07 | +nan | 399 |
| 20261230/05 | 21 | 5 | 3.56 | -0.59 | 2.97 | 0.68 | -2.81 | 361 |
| 20261230/06 | 22 | 1 | 2.98 | -2.97 | 0.01 | -1.83 | +0.50 | 406 |
| 20261230/07 | 21 | 8 | 2.32 | 7.05 | 9.38 | 7.85 | -1.28 | 299 |
| 20261230/08 | 23 | 6 | 4.44 | 0.32 | 4.76 | 1.99 | -0.68 | 293 |
| 20261230/09 | 23 | 1 | 2.81 | -4.05 | -1.24 | -3.14 | -0.50 | 321 |
| 20261230/10 | 21 | 0 | 0.82 | -3.54 | -2.72 | -3.27 | +nan | 318 |
| 20261230/10 | 22 | 1 | 1.63 | -2.54 | -0.90 | -1.98 | +0.50 | 321 |
| 20261230/11 | 22 | 6 | 3.46 | -23.06 | -19.60 | -21.76 | -5.70 | 308 |
| 20261230/12 | 23 | 14 | 3.74 | -2.75 | 0.99 | -1.47 | +0.18 | 411 |
| 20261230/13 | 20 | 10 | 3.47 | -12.35 | -8.88 | -11.20 | -2.88 | 473 |
| 20261230/14 | 21 | 5 | 3.21 | 12.33 | 15.55 | 13.45 | +0.00 | 431 |
| 20261230/15 | 23 | 10 | 2.81 | 5.12 | 7.92 | 6.18 | +0.16 | 424 |
| 20261230/15 | 24 | 3 | 0.35 | -4.56 | -4.21 | -4.43 | +0.26 | 394 |
| 20261230/16 | 25 | 2 | 4.40 | -8.46 | -4.06 | -6.62 | -0.09 | 304 |
| 20261230/17 | 25 | 17 | 5.31 | -0.01 | 5.29 | 2.26 | +0.33 | 339 |
| 20261230/18 | 24 | 6 | 5.74 | -0.59 | 5.15 | 2.00 | +0.04 | 299 |
| 20261230/19 | 25 | 6 | 3.63 | -2.13 | 1.50 | -0.65 | -1.15 | 319 |
| 20261230/20 | 25 | 12 | 3.64 | -23.49 | -19.84 | -22.08 | -2.69 | 366 |
| 20261230/21 | 25 | 2 | 1.43 | 5.25 | 6.69 | 5.88 | -0.67 | 361 |
| 20261231/00 | 21 | 42 | 3.48 | -9.06 | -5.58 | -7.78 | +0.42 | 377 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -35.88 | -34.65 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.93 | -28.28 | -24.35 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.42 | -23.50 | -20.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.56 | -20.00 | -19.44 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.09 | -25.64 | -17.55 |
| US x Iran effective ceasefire continues through January 31, 2027? | 0.44 | -16.45 | -16.01 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 22.86 | 7.73 | 30.59 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 16.68 | 16.79 | 33.47 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 13.26 | 34.07 | 47.34 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 35.16 | 13.36 | 48.52 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.53 | 36.83 | 56.36 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 24.42 | 51.86 | 76.28 |