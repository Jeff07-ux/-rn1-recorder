# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 285 (246.1 h of data).
- **Reward:** $1,123.88 (pessimistic $465.79, optimistic $1,558.12).
- **Fill PnL** (marked to mid): $-488.75 on 3,260 fills, $62,729 traded.
- **Net:** $635.13, pessimistic $-22.95. That is about $62 per day (pessimistic $-2).
- **Hours with a positive net:** 187 of 285.

- **Open inventory now:** $342.41 across 21 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $623.26, pessimistic $-34.82. Inventory at liquidation $330.54 against $342.41 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +63.51% (pessimistic -2.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 24 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $151.96 (pessimistic $56.39, optimistic $207.61).
- **Fill PnL** (marked to mid): $-109.44 on 511 fills, $11,312 traded.
- **Net:** $42.52, pessimistic $-53.05. That is about $49 per day (pessimistic $-62).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/12 | 23 | 12 | 3.51 | 2.98 | 6.49 | 4.25 | -0.09 | 375 |
| 20261230/13 | 20 | 7 | 2.54 | -5.85 | -3.31 | -5.04 | -2.67 | 392 |
| 20261230/14 | 20 | 3 | 2.05 | 6.59 | 8.64 | 7.25 | -0.47 | 373 |
| 20261230/15 | 23 | 14 | 2.39 | 4.73 | 7.12 | 5.70 | +0.15 | 451 |
| 20261230/15 | 21 | 1 | 0.23 | -10.33 | -10.10 | -10.25 | -0.50 | 482 |
| 20261230/16 | 21 | 12 | 1.72 | 3.23 | 4.95 | 3.87 | -3.22 | 388 |
| 20261230/17 | 22 | 12 | 3.64 | 2.01 | 5.65 | 3.52 | -1.00 | 247 |
| 20261230/18 | 22 | 8 | 5.42 | 1.31 | 6.73 | 3.66 | -0.24 | 252 |
| 20261230/19 | 22 | 4 | 3.21 | 2.14 | 5.36 | 3.40 | -1.82 | 226 |
| 20261230/20 | 23 | 14 | 4.43 | -31.43 | -27.01 | -29.60 | -2.05 | 553 |
| 20261230/21 | 20 | 5 | 1.11 | 13.47 | 14.58 | 13.94 | -0.12 | 514 |
| 20261231/00 | 17 | 39 | 2.04 | -5.45 | -3.42 | -4.74 | +0.40 | 530 |
| 20261231/01 | 17 | 5 | 2.93 | -12.71 | -9.78 | -11.38 | -0.54 | 453 |
| 20261231/02 | 19 | 17 | 3.96 | 3.72 | 7.67 | 5.68 | +0.15 | 349 |
| 20261231/03 | 20 | 10 | 6.58 | 3.83 | 10.41 | 5.64 | +0.75 | 388 |
| 20261231/04 | 20 | 9 | 5.76 | -14.87 | -9.11 | -12.63 | +0.33 | 362 |
| 20261231/05 | 19 | 80 | 18.80 | -31.01 | -12.21 | -20.55 | -0.08 | 439 |
| 20261231/05 | 24 | 4 | 4.50 | -5.80 | -1.30 | -3.98 | -0.34 | 415 |
| 20261231/06 | 24 | 12 | 6.78 | -0.21 | 6.57 | 2.46 | -1.77 | 399 |
| 20261231/07 | 25 | 30 | 4.45 | -3.90 | 0.55 | -2.24 | -1.24 | 445 |
| 20261231/08 | 25 | 34 | 4.11 | 23.88 | 27.99 | 25.36 | +0.00 | 381 |
| 20261231/09 | 25 | 34 | 4.32 | 23.98 | 28.30 | 25.37 | +0.52 | 284 |
| 20261231/10 | 28 | 33 | 3.80 | -4.23 | -0.43 | -2.92 | -0.73 | 326 |
| 20261231/11 | 27 | 23 | 5.06 | -3.16 | 1.90 | -1.13 | -0.75 | 263 |
| 20261231/12 | 26 | 29 | 3.75 | 6.84 | 10.59 | 8.41 | -1.05 | 323 |
| 20261231/13 | 28 | 16 | 4.06 | -9.41 | -5.35 | -7.97 | -1.04 | 284 |
| 20261231/14 | 27 | 5 | 3.64 | 2.69 | 6.34 | 4.01 | -1.50 | 264 |
| 20261231/15 | 27 | 22 | 4.00 | 14.94 | 18.94 | 16.40 | -0.05 | 322 |
| 20261231/16 | 28 | 8 | 1.87 | -17.55 | -15.67 | -16.85 | +0.51 | 325 |
| 20261231/16 | 28 | 10 | 2.33 | 5.85 | 8.18 | 6.59 | +0.75 | 333 |
| 20261231/17 | 29 | 41 | 7.05 | -3.98 | 3.07 | -0.67 | +0.45 | 415 |
| 20261231/18 | 27 | 21 | 7.54 | 18.03 | 25.57 | 21.68 | +0.42 | 322 |
| 20261231/19 | 26 | 37 | 7.56 | -1.88 | 5.68 | 0.66 | -1.00 | 399 |
| 20261231/20 | 22 | 17 | 8.17 | -60.77 | -52.60 | -57.79 | -1.24 | 355 |
| 20261231/21 | 22 | 29 | 13.02 | -11.50 | 1.52 | -6.66 | +0.23 | 346 |
| 20261231/21 | 21 | 4 | 1.05 | -2.42 | -1.37 | -2.07 | +0.67 | 460 |
| 20261231/22 | 22 | 25 | 7.38 | 2.49 | 9.87 | 5.10 | -0.45 | 374 |
| 20261231/23 | 22 | 92 | 23.18 | -7.93 | 15.25 | 0.36 | +0.60 | 373 |
| 20270101/00 | 23 | 17 | 10.36 | -5.83 | 4.53 | -1.94 | -1.93 | 256 |
| 20270101/01 | 26 | 17 | 10.99 | 8.61 | 19.60 | 12.69 | +0.54 | 267 |
| 20270101/02 | 25 | 23 | 6.48 | -31.77 | -25.29 | -29.44 | -0.52 | 333 |
| 20270101/03 | 24 | 7 | 3.65 | -8.37 | -4.72 | -7.01 | -1.86 | 296 |
| 20270101/09 | 23 | 5 | 0.76 | -33.28 | -32.52 | -33.04 | -0.38 | 413 |
| 20270101/10 | 21 | 21 | 4.62 | -1.73 | 2.89 | -0.12 | +0.16 | 381 |
| 20270101/11 | 22 | 8 | 3.43 | 12.94 | 16.37 | 14.13 | -0.92 | 410 |
| 20270101/12 | 23 | 19 | 3.82 | 9.98 | 13.80 | 11.18 | +1.01 | 282 |
| 20270101/13 | 25 | 15 | 4.61 | 6.82 | 11.43 | 8.43 | +0.45 | 301 |
| 20270101/14 | 24 | 23 | 8.62 | -2.21 | 6.41 | 0.86 | +0.27 | 342 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Ornn H200 Index be between $4.50 and $5.00 on December 31, 2026? | 6.88 | -47.81 | -40.93 |
| US x Cuba effective ceasefire continues through January 5, 2027? | 4.86 | -40.54 | -35.68 |
| US x Iran effective ceasefire continues through January 3, 2027? | 10.02 | -44.73 | -34.71 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.48 | -31.00 | -27.52 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.65 | -28.28 | -24.64 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.48 | -23.50 | -20.02 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.76 | -28.65 | -17.89 |
| Next Grok Model (4.8+) released by January 7, 2027? | 8.79 | -26.47 | -17.68 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.23 | 25.90 | 44.13 |
| O/U 7.5 Rounds | 27.52 | 17.40 | 44.92 |
| Israel x Iran ceasefire continues through January 3, 2027? | 11.06 | 38.25 | 49.31 |
| Israel x Iran ceasefire continues through January 2, 2027? | 29.61 | 24.04 | 53.65 |
| Will Trump veto the chip export bill? | 32.18 | 32.96 | 65.14 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.44 | 34.97 | 66.41 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |
| Israel x Iran ceasefire continues through January 31, 2027? | 16.78 | 59.63 | 76.40 |