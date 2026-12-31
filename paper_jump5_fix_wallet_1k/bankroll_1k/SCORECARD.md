# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 265 (228.5 h of data).
- **Reward:** $1,080.17 (pessimistic $443.72, optimistic $1,521.94).
- **Fill PnL** (marked to mid): $-577.09 on 2,625 fills, $52,071 traded.
- **Net:** $503.08, pessimistic $-133.37. That is about $53 per day (pessimistic $-14).
- **Hours with a positive net:** 160 of 265.

- **Open inventory now:** $460.37 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $484.89, pessimistic $-151.56. Inventory at liquidation $442.18 against $460.37 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +50.31% (pessimistic -13.34%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 25 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $147.40 (pessimistic $61.75, optimistic $197.43).
- **Fill PnL** (marked to mid): $-53.47 on 387 fills, $8,404 traded.
- **Net:** $93.92, pessimistic $8.27. That is about $106 per day (pessimistic $9).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| Will SpaceX have between 100-119 launches in 2027? | 0.83 | -16.50 | -15.67 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 16.82 | 16.79 | 33.61 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 24.21 | 9.42 | 33.63 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 13.26 | 34.07 | 47.34 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 35.16 | 13.36 | 48.52 |
| Will 4 Jensen Huang affairs be reported by December 31? | 26.79 | 29.29 | 56.07 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.53 | 36.83 | 56.36 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |