# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 278 (239.6 h of data).
- **Reward:** $1,160.59 (pessimistic $474.69, optimistic $1,632.80).
- **Fill PnL** (marked to mid): $-617.60 on 2,998 fills, $59,727 traded.
- **Net:** $542.98, pessimistic $-142.91. That is about $54 per day (pessimistic $-14).
- **Hours with a positive net:** 168 of 278.

- **Open inventory now:** $447.08 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $535.46, pessimistic $-150.43. Inventory at liquidation $439.56 against $447.08 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +54.30% (pessimistic -14.29%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $182.39 (pessimistic $74.96, optimistic $244.82).
- **Fill PnL** (marked to mid): $-44.17 on 618 fills, $13,491 traded.
- **Net:** $138.22, pessimistic $30.79. That is about $156 per day (pessimistic $35).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/01 | 23 | 13 | 4.22 | -9.13 | -4.91 | -7.59 | -0.76 | 232 |
| 20261231/02 | 25 | 9 | 5.97 | -2.13 | 3.84 | 0.46 | +0.22 | 285 |
| 20261231/03 | 24 | 12 | 5.09 | 4.57 | 9.67 | 6.67 | +0.54 | 440 |
| 20261231/04 | 25 | 17 | 12.06 | 21.87 | 33.93 | 27.09 | +0.83 | 372 |
| 20261231/05 | 22 | 49 | 16.76 | 3.78 | 20.54 | 12.65 | -0.01 | 436 |
| 20261231/05 | 22 | 25 | 11.07 | -2.91 | 8.16 | 1.95 | +1.05 | 352 |
| 20261231/06 | 22 | 25 | 20.73 | 22.42 | 43.15 | 31.78 | -0.64 | 298 |
| 20261231/07 | 23 | 26 | 12.45 | -17.30 | -4.85 | -12.56 | -0.45 | 434 |
| 20261231/08 | 23 | 20 | 4.59 | 0.35 | 4.94 | 1.98 | -0.35 | 452 |
| 20261231/09 | 23 | 14 | 4.49 | -5.73 | -1.24 | -4.21 | -0.66 | 411 |
| 20261231/10 | 22 | 32 | 4.21 | -21.53 | -17.33 | -20.01 | -0.42 | 364 |
| 20261231/11 | 25 | 16 | 4.56 | -7.05 | -2.50 | -5.46 | -0.89 | 460 |
| 20261231/12 | 24 | 31 | 4.72 | 1.85 | 6.57 | 3.78 | -0.43 | 468 |
| 20261231/13 | 25 | 19 | 4.72 | -1.73 | 2.99 | -0.04 | -0.65 | 326 |
| 20261231/14 | 26 | 5 | 3.64 | 2.09 | 5.73 | 3.35 | -0.96 | 417 |
| 20261231/15 | 26 | 19 | 3.78 | -4.71 | -0.93 | -3.41 | +0.03 | 478 |
| 20261231/16 | 25 | 0 | 1.95 | 2.86 | 4.80 | 3.46 | +nan | 481 |
| 20261231/16 | 28 | 7 | 2.42 | -0.66 | 1.76 | 0.21 | +0.26 | 546 |
| 20261231/17 | 27 | 37 | 5.34 | -0.86 | 4.49 | 1.40 | +0.20 | 549 |
| 20261231/18 | 28 | 27 | 5.79 | -6.28 | -0.49 | -3.24 | +0.18 | 459 |
| 20261231/19 | 26 | 52 | 13.47 | -16.80 | -3.33 | -11.70 | -1.08 | 510 |
| 20261231/20 | 24 | 37 | 12.01 | -40.41 | -28.40 | -36.01 | +0.48 | 436 |
| 20261231/21 | 24 | 32 | 11.04 | -1.59 | 9.45 | 2.77 | -0.30 | 458 |
| 20261231/21 | 23 | 15 | 1.47 | -13.25 | -11.78 | -12.71 | -1.74 | 575 |
| 20261231/22 | 23 | 92 | 10.05 | 38.98 | 49.02 | 42.59 | +1.08 | 447 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -35.88 | -34.65 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| US x Iran effective ceasefire continues through January 8, 2027? | 2.60 | -33.93 | -31.33 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.93 | -28.28 | -24.35 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.42 | -23.50 | -20.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.56 | -20.00 | -19.44 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.09 | -25.64 | -17.55 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 26.29 | 6.36 | 32.65 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 17.13 | 19.29 | 36.42 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 13.26 | 34.07 | 47.34 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 35.16 | 13.36 | 48.52 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.53 | 36.83 | 56.36 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 28.06 | 41.61 | 69.67 |