# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 310 (267.4 h of data).
- **Reward:** $1,492.56 (pessimistic $607.07, optimistic $2,094.32).
- **Fill PnL** (marked to mid): $-798.61 on 4,438 fills, $91,699 traded.
- **Net:** $693.95, pessimistic $-191.54. That is about $62 per day (pessimistic $-17).
- **Hours with a positive net:** 192 of 310.

- **Open inventory now:** $372.33 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $681.71, pessimistic $-203.78. Inventory at liquidation $360.09 against $372.33 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +69.40% (pessimistic -19.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $200.17 (pessimistic $75.37, optimistic $295.39).
- **Fill PnL** (marked to mid): $-137.28 on 1,095 fills, $26,258 traded.
- **Net:** $62.89, pessimistic $-61.91. That is about $71 per day (pessimistic $-70).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/08 | 23 | 10 | 2.81 | -11.52 | -8.71 | -10.52 | -0.26 | 351 |
| 20261231/09 | 24 | 25 | 5.67 | 9.90 | 15.57 | 11.83 | +0.72 | 281 |
| 20261231/10 | 23 | 23 | 7.32 | -4.65 | 2.67 | -1.94 | -1.14 | 346 |
| 20261231/11 | 0 | 0 | 0.00 | -0.24 | -0.24 | -0.24 | +nan | 315 |
| 20261231/11 | 26 | 19 | 5.77 | -7.54 | -1.77 | -5.32 | -1.48 | 384 |
| 20261231/12 | 26 | 32 | 3.51 | -11.92 | -8.42 | -10.48 | -0.70 | 264 |
| 20261231/13 | 28 | 17 | 4.69 | 3.45 | 8.15 | 5.14 | -0.16 | 280 |
| 20261231/14 | 27 | 8 | 4.40 | 11.47 | 15.87 | 13.01 | +0.79 | 284 |
| 20261231/15 | 28 | 14 | 3.58 | 2.53 | 6.10 | 3.84 | +1.69 | 542 |
| 20261231/16 | 26 | 20 | 2.20 | -29.08 | -26.89 | -28.10 | -1.89 | 519 |
| 20261231/16 | 29 | 10 | 5.08 | 11.70 | 16.77 | 13.98 | +0.69 | 502 |
| 20261231/17 | 28 | 27 | 7.77 | 8.67 | 16.44 | 12.56 | +0.91 | 601 |
| 20261231/18 | 26 | 47 | 7.27 | 0.82 | 8.09 | 4.12 | +0.09 | 338 |
| 20261231/19 | 26 | 21 | 7.92 | -15.54 | -7.62 | -12.41 | -1.07 | 465 |
| 20261231/20 | 26 | 20 | 10.08 | -28.84 | -18.76 | -24.95 | +0.58 | 471 |
| 20261231/21 | 26 | 46 | 14.24 | -11.02 | 3.21 | -5.60 | +0.15 | 523 |
| 20261231/21 | 24 | 4 | 1.81 | -8.54 | -6.73 | -7.88 | +1.26 | 483 |
| 20261231/22 | 26 | 85 | 12.15 | 25.40 | 37.56 | 29.89 | +0.60 | 451 |
| 20261231/23 | 25 | 118 | 31.89 | 18.14 | 50.03 | 30.28 | +0.59 | 418 |
| 20270101/00 | 26 | 20 | 14.86 | -12.98 | 1.88 | -7.61 | -3.07 | 403 |
| 20270101/01 | 26 | 24 | 16.87 | -23.07 | -6.20 | -16.75 | -0.65 | 336 |
| 20270101/02 | 27 | 25 | 9.98 | -9.21 | 0.77 | -5.67 | -0.72 | 396 |
| 20270101/03 | 26 | 4 | 3.94 | -5.18 | -1.24 | -3.83 | -2.50 | 346 |
| 20270101/09 | 22 | 5 | 0.99 | -24.30 | -23.31 | -23.97 | -0.46 | 453 |
| 20270101/10 | 20 | 23 | 5.82 | -11.62 | -5.80 | -9.63 | +0.40 | 450 |
| 20270101/11 | 22 | 13 | 5.98 | 7.65 | 13.63 | 9.41 | -0.55 | 485 |
| 20270101/12 | 22 | 13 | 3.60 | -1.65 | 1.95 | -0.34 | +0.99 | 308 |
| 20270101/13 | 25 | 20 | 8.11 | -1.58 | 6.53 | 1.19 | -0.73 | 249 |
| 20270101/14 | 26 | 24 | 12.29 | 12.87 | 25.16 | 17.13 | +0.96 | 269 |
| 20270101/15 | 24 | 10 | 6.62 | 4.68 | 11.31 | 7.26 | +0.19 | 302 |
| 20270101/15 | 24 | 11 | 9.78 | 10.62 | 20.41 | 14.24 | -0.32 | 312 |
| 20270101/16 | 24 | 37 | 16.01 | 5.19 | 21.20 | 11.02 | -0.23 | 392 |
| 20270101/17 | 23 | 30 | 13.76 | -0.14 | 13.62 | 5.10 | +0.56 | 330 |
| 20270101/18 | 25 | 81 | 19.48 | -3.53 | 15.96 | 4.31 | +0.03 | 327 |
| 20270101/19 | 26 | 44 | 12.74 | 2.15 | 14.89 | 6.89 | -0.04 | 395 |
| 20270101/20 | 25 | 81 | 10.79 | -15.31 | -4.52 | -11.32 | +0.12 | 363 |
| 20270101/20 | 26 | 64 | 4.57 | -4.07 | 0.50 | -2.30 | +0.10 | 381 |
| 20270101/21 | 26 | 205 | 20.02 | 23.05 | 43.06 | 30.57 | -0.31 | 555 |
| 20270101/22 | 24 | 352 | 12.88 | -90.37 | -77.49 | -85.55 | +0.18 | 84 |
| 20270101/23 | 15 | 19 | 11.83 | -28.77 | -16.94 | -24.26 | -1.59 | 487 |
| 20270102/00 | 16 | 12 | 3.38 | -9.46 | -6.08 | -8.16 | -2.31 | 518 |
| 20270102/01 | 16 | 10 | 4.39 | -22.97 | -18.58 | -21.03 | -1.34 | 348 |
| 20270102/02 | 18 | 2 | 0.56 | 19.72 | 20.28 | 19.95 | +2.70 | 384 |
| 20270102/02 | 19 | 11 | 2.27 | -13.81 | -11.54 | -12.88 | -1.47 | 283 |
| 20270102/03 | 21 | 10 | 3.18 | -32.88 | -29.70 | -31.63 | -1.38 | 371 |
| 20270102/04 | 21 | 6 | 2.64 | 12.56 | 15.19 | 13.66 | -0.32 | 374 |
| 20270102/05 | 20 | 5 | 4.92 | -6.59 | -1.67 | -4.41 | +0.07 | 434 |
| 20270102/06 | 21 | 12 | 4.55 | 6.97 | 11.52 | 8.90 | -0.49 | 372 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 8, 2027? | 15.00 | -64.90 | -49.90 |
| Will Doumbe win by KO/TKO/DQ? | 13.49 | -53.39 | -39.90 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.37 | -39.79 | -33.42 |
| Next Grok Model (4.8+) released by January 7, 2027? | 5.84 | -35.36 | -29.52 |
| US x Iran effective ceasefire continues through January 3, 2027? | 8.61 | -33.48 | -24.88 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 22.89 | -47.57 | -24.69 |
| Israel x Iran ceasefire continues through January 5, 2027? | 22.26 | -44.85 | -22.59 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.80 | -23.50 | -20.70 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 28.47 | 14.85 | 43.32 |
| O/U 7.5 Rounds | 27.83 | 17.40 | 45.23 |
| Israel x Iran ceasefire continues through January 3, 2027? | 20.41 | 31.13 | 51.53 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.46 | 44.16 | 63.61 |
| Will 4 Jensen Huang affairs be reported by December 31? | 30.76 | 45.32 | 76.08 |
| Israel x Iran ceasefire continues through January 31, 2027? | 31.01 | 46.44 | 77.45 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |
| Israel x Iran ceasefire continues through January 2, 2027? | 43.12 | 69.45 | 112.56 |