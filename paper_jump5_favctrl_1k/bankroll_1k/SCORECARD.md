# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 295 (254.2 h of data).
- **Reward:** $1,461.84 (pessimistic $601.41, optimistic $2,025.36).
- **Fill PnL** (marked to mid): $-696.53 on 4,276 fills, $87,154 traded.
- **Net:** $765.31, pessimistic $-95.12. That is about $72 per day (pessimistic $-9).
- **Hours with a positive net:** 180 of 295.

- **Open inventory now:** $377.31 across 29 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $757.15, pessimistic $-103.28. Inventory at liquidation $369.15 against $377.31 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +76.53% (pessimistic -9.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 29 markets with about $2,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.7 h of data).
- **Reward:** $280.06 (pessimistic $107.57, optimistic $395.79).
- **Fill PnL** (marked to mid): $-62.11 on 1,150 fills, $26,492 traded.
- **Net:** $217.95, pessimistic $45.46. That is about $265 per day (pessimistic $55).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/20 | 20 | 19 | 3.54 | -10.65 | -7.11 | -9.11 | -2.07 | 471 |
| 20261230/21 | 21 | 2 | 1.32 | 2.99 | 4.31 | 3.62 | -0.56 | 407 |
| 20261231/00 | 19 | 1 | 2.12 | 2.58 | 4.71 | 3.30 | +1.45 | 411 |
| 20261231/01 | 19 | 10 | 4.36 | -18.90 | -14.53 | -17.13 | -0.86 | 100 |
| 20261231/02 | 23 | 13 | 4.00 | 0.76 | 4.76 | 2.45 | -0.22 | 131 |
| 20261231/03 | 22 | 11 | 4.23 | -7.56 | -3.33 | -5.74 | +0.20 | 276 |
| 20261231/04 | 22 | 16 | 8.16 | 9.67 | 17.83 | 12.82 | +0.14 | 369 |
| 20261231/05 | 21 | 41 | 13.14 | -7.25 | 5.90 | -1.59 | -1.60 | 494 |
| 20261231/05 | 22 | 15 | 13.94 | -7.94 | 6.00 | -1.62 | +0.78 | 376 |
| 20261231/06 | 26 | 13 | 5.29 | 0.67 | 5.96 | 2.70 | -1.51 | 329 |
| 20261231/07 | 26 | 23 | 6.29 | -23.98 | -17.69 | -21.62 | +0.07 | 460 |
| 20261231/08 | 27 | 30 | 5.74 | 11.00 | 16.74 | 13.10 | -0.19 | 318 |
| 20261231/09 | 27 | 25 | 6.00 | 30.22 | 36.22 | 32.42 | -0.34 | 460 |
| 20261231/10 | 27 | 49 | 4.15 | -19.44 | -15.29 | -18.07 | -0.78 | 223 |
| 20261231/11 | 28 | 14 | 6.71 | 2.68 | 9.40 | 5.42 | -0.32 | 311 |
| 20261231/12 | 27 | 57 | 4.94 | 11.22 | 16.17 | 13.12 | -0.11 | 234 |
| 20261231/13 | 30 | 15 | 4.99 | 9.67 | 14.66 | 11.47 | -0.88 | 292 |
| 20261231/14 | 29 | 3 | 4.64 | 8.63 | 13.27 | 10.26 | -2.75 | 215 |
| 20261231/15 | 31 | 23 | 4.25 | 9.65 | 13.89 | 11.22 | +0.15 | 328 |
| 20261231/16 | 31 | 5 | 2.15 | -10.69 | -8.53 | -9.90 | -0.17 | 261 |
| 20261231/16 | 31 | 14 | 3.01 | 3.92 | 6.94 | 5.07 | +0.43 | 422 |
| 20261231/17 | 29 | 47 | 7.82 | 16.94 | 24.76 | 20.51 | +0.67 | 477 |
| 20261231/18 | 29 | 36 | 8.26 | 17.96 | 26.22 | 21.99 | +0.04 | 350 |
| 20261231/19 | 27 | 48 | 14.76 | -0.20 | 14.56 | 4.94 | -0.91 | 402 |
| 20261231/20 | 24 | 27 | 13.06 | -71.44 | -58.38 | -66.72 | -0.89 | 413 |
| 20261231/21 | 25 | 27 | 14.56 | -16.81 | -2.25 | -11.51 | +0.43 | 446 |
| 20261231/21 | 23 | 8 | 1.72 | -13.08 | -11.36 | -12.49 | -0.05 | 514 |
| 20261231/22 | 24 | 100 | 13.88 | 10.33 | 24.21 | 15.56 | +0.54 | 361 |
| 20261231/23 | 26 | 120 | 34.55 | 22.66 | 57.21 | 37.36 | +0.70 | 316 |
| 20270101/00 | 27 | 26 | 13.68 | -23.87 | -10.18 | -18.76 | -0.80 | 352 |
| 20270101/01 | 28 | 50 | 19.75 | 10.74 | 30.49 | 18.62 | -0.23 | 309 |
| 20270101/02 | 28 | 18 | 6.30 | -53.65 | -47.35 | -51.48 | -2.17 | 336 |
| 20270101/03 | 27 | 4 | 3.56 | -6.76 | -3.20 | -5.45 | -2.00 | 461 |
| 20270101/09 | 26 | 7 | 1.05 | 1.00 | 2.05 | 1.34 | -0.57 | 485 |
| 20270101/10 | 24 | 46 | 8.05 | -10.49 | -2.44 | -7.54 | -0.62 | 433 |
| 20270101/11 | 25 | 13 | 6.39 | 10.10 | 16.49 | 12.04 | -0.20 | 300 |
| 20270101/12 | 28 | 10 | 4.26 | -4.34 | -0.08 | -2.75 | +0.20 | 415 |
| 20270101/13 | 27 | 13 | 6.36 | 0.35 | 6.71 | 2.46 | -1.14 | 434 |
| 20270101/14 | 26 | 31 | 10.06 | -2.58 | 7.48 | 1.30 | +0.27 | 413 |
| 20270101/15 | 25 | 10 | 6.33 | 4.52 | 10.85 | 6.85 | +0.52 | 454 |
| 20270101/15 | 26 | 28 | 8.58 | -2.28 | 6.30 | 1.12 | -0.69 | 330 |
| 20270101/16 | 27 | 30 | 18.19 | 9.55 | 27.74 | 16.41 | +0.22 | 404 |
| 20270101/17 | 28 | 49 | 21.37 | 15.26 | 36.63 | 24.19 | +0.13 | 366 |
| 20270101/18 | 28 | 104 | 21.55 | -1.37 | 20.18 | 7.30 | +0.14 | 284 |
| 20270101/19 | 29 | 62 | 15.85 | -18.76 | -2.91 | -12.60 | -0.53 | 359 |
| 20270101/20 | 28 | 109 | 11.96 | -22.86 | -10.90 | -18.43 | +0.27 | 448 |
| 20270101/20 | 29 | 78 | 5.42 | -15.67 | -10.24 | -13.68 | -0.14 | 306 |
| 20270101/21 | 29 | 180 | 13.55 | 117.36 | 130.91 | 122.31 | -0.04 | 377 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Ornn H200 Index be between $4.50 and $5.00 on December 31, 2026? | 7.11 | -47.91 | -40.80 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.33 | -32.00 | -28.67 |
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.25 | -28.40 | -24.15 |
| Next Grok Model (4.8+) released by January 7, 2027? | 8.25 | -32.38 | -24.13 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.27 | -28.28 | -24.01 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.80 | -28.65 | -19.85 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 6.60 | -25.54 | -18.94 |
| O/U 7.5 Rounds | 25.72 | 17.75 | 43.47 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 21.30 | 25.45 | 46.75 |
| Will Magnus Carlsen win the 2026 FIDE World Rapid Open Championship? | 7.57 | 40.83 | 48.40 |
| Israel x Iran ceasefire continues through January 4, 2027? | 21.95 | 39.29 | 61.23 |
| Israel x Iran ceasefire continues through January 3, 2027? | 19.06 | 43.35 | 62.41 |
| Israel x Iran ceasefire continues through January 1, 2027? | 27.85 | 41.73 | 69.59 |
| Israel x Iran ceasefire continues through January 2, 2027? | 49.26 | 66.90 | 116.16 |
| Israel x Iran ceasefire continues through January 31, 2027? | 28.05 | 104.84 | 132.88 |