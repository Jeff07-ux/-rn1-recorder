# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 291 (251.2 h of data).
- **Reward:** $1,328.19 (pessimistic $543.79, optimistic $1,849.87).
- **Fill PnL** (marked to mid): $-655.67 on 3,436 fills, $68,058 traded.
- **Net:** $672.53, pessimistic $-111.87. That is about $64 per day (pessimistic $-11).
- **Hours with a positive net:** 181 of 291.

- **Open inventory now:** $268.69 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $662.56, pessimistic $-121.84. Inventory at liquidation $258.72 against $268.69 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +67.25% (pessimistic -11.19%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 26 markets with about $2,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $199.03 (pessimistic $75.18, optimistic $272.35).
- **Fill PnL** (marked to mid): $-91.85 on 640 fills, $13,551 traded.
- **Net:** $107.18, pessimistic $-16.67. That is about $125 per day (pessimistic $-19).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/13 | 20 | 9 | 2.40 | -6.17 | -3.77 | -5.30 | -2.58 | 377 |
| 20261230/14 | 20 | 5 | 3.16 | 10.20 | 13.36 | 11.46 | -0.02 | 404 |
| 20261230/15 | 22 | 19 | 2.37 | 9.69 | 12.06 | 10.66 | -0.41 | 430 |
| 20261230/15 | 21 | 0 | 0.27 | -2.56 | -2.28 | -2.47 | +nan | 428 |
| 20261230/16 | 20 | 10 | 3.23 | 11.82 | 15.05 | 13.18 | -2.98 | 433 |
| 20261230/17 | 20 | 18 | 3.67 | -5.84 | -2.17 | -4.36 | -0.72 | 402 |
| 20261230/18 | 19 | 4 | 4.53 | 6.86 | 11.39 | 8.91 | +0.38 | 322 |
| 20261230/19 | 20 | 5 | 3.91 | -1.48 | 2.43 | 0.22 | -3.89 | 331 |
| 20261230/20 | 21 | 15 | 4.38 | -24.62 | -20.24 | -22.71 | -1.30 | 525 |
| 20261230/21 | 20 | 7 | 1.43 | 6.18 | 7.61 | 6.82 | -0.55 | 390 |
| 20261231/00 | 18 | 43 | 1.71 | -26.15 | -24.44 | -25.56 | +0.10 | 393 |
| 20261231/01 | 21 | 8 | 4.09 | -15.32 | -11.23 | -13.63 | -0.67 | 243 |
| 20261231/02 | 22 | 13 | 5.37 | -2.38 | 2.98 | -0.03 | +0.18 | 305 |
| 20261231/03 | 20 | 9 | 6.91 | 1.26 | 8.16 | 3.17 | +0.73 | 426 |
| 20261231/04 | 21 | 28 | 7.45 | 4.04 | 11.48 | 6.59 | -0.47 | 291 |
| 20261231/05 | 23 | 25 | 11.52 | -6.90 | 4.62 | -1.38 | -0.47 | 356 |
| 20261231/05 | 23 | 4 | 9.69 | -15.45 | -5.76 | -11.02 | -2.71 | 468 |
| 20261231/06 | 22 | 27 | 21.99 | 16.93 | 38.92 | 27.13 | -0.61 | 267 |
| 20261231/07 | 22 | 11 | 13.11 | -33.88 | -20.77 | -28.46 | -3.90 | 346 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Doumbe win by KO/TKO/DQ? | 13.49 | -53.39 | -39.90 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.37 | -39.79 | -33.42 |
| US x Iran effective ceasefire continues through January 8, 2027? | 7.68 | -40.90 | -33.22 |
| Next Grok Model (4.8+) released by January 7, 2027? | 5.84 | -35.36 | -29.52 |
| US x Iran effective ceasefire continues through January 3, 2027? | 8.61 | -33.49 | -24.88 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 22.89 | -47.57 | -24.69 |
| US x Iran effective ceasefire continues through January 31, 2027? | 3.29 | -27.78 | -24.49 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.80 | -23.50 | -20.70 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 26.79 | 12.77 | 39.56 |
| Will Jake Paul win by decision? | 6.67 | 35.69 | 42.37 |
| O/U 7.5 Rounds | 27.83 | 17.40 | 45.23 |
| Israel x Iran ceasefire continues through January 3, 2027? | 13.34 | 41.87 | 55.20 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.46 | 44.16 | 63.61 |
| Will 4 Jensen Huang affairs be reported by December 31? | 30.76 | 45.32 | 76.08 |
| Israel x Iran ceasefire continues through January 31, 2027? | 22.76 | 62.08 | 84.84 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |