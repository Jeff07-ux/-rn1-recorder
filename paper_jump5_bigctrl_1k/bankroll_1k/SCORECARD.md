# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 304 (262.3 h of data).
- **Reward:** $1,418.28 (pessimistic $582.17, optimistic $1,975.49).
- **Fill PnL** (marked to mid): $-979.45 on 4,161 fills, $85,872 traded.
- **Net:** $438.84, pessimistic $-397.28. That is about $40 per day (pessimistic $-36).
- **Hours with a positive net:** 181 of 304.

- **Open inventory now:** $350.65 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $428.09, pessimistic $-408.03. Inventory at liquidation $339.90 against $350.65 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +43.88% (pessimistic -39.73%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.7 h of data).
- **Reward:** $136.07 (pessimistic $51.55, optimistic $196.90).
- **Fill PnL** (marked to mid): $5.61 on 928 fills, $22,180 traded.
- **Net:** $141.68, pessimistic $57.15. That is about $172 per day (pessimistic $69).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/06 | 22 | 48 | 18.04 | 13.30 | 31.34 | 22.23 | -0.77 | 256 |
| 20261231/07 | 22 | 18 | 13.60 | -26.24 | -12.64 | -20.74 | -3.12 | 457 |
| 20261231/08 | 22 | 9 | 3.30 | -0.67 | 2.62 | 0.49 | +0.33 | 467 |
| 20261231/09 | 23 | 33 | 5.32 | 2.44 | 7.77 | 4.49 | +0.56 | 470 |
| 20261231/10 | 22 | 27 | 5.67 | -37.42 | -31.74 | -35.10 | -0.36 | 401 |
| 20261231/11 | 0 | 0 | 0.00 | -0.24 | -0.24 | -0.24 | +nan | 370 |
| 20261231/11 | 27 | 21 | 5.03 | 5.66 | 10.68 | 7.72 | -0.85 | 417 |
| 20261231/12 | 26 | 50 | 4.45 | -7.60 | -3.15 | -5.56 | +0.14 | 233 |
| 20261231/13 | 28 | 14 | 4.63 | -5.77 | -1.14 | -3.80 | -0.31 | 256 |
| 20261231/14 | 29 | 1 | 4.71 | 5.77 | 10.49 | 7.48 | +0.50 | 221 |
| 20261231/15 | 28 | 18 | 3.62 | 9.33 | 12.95 | 10.68 | +0.58 | 404 |
| 20261231/16 | 28 | 7 | 1.37 | -18.69 | -17.32 | -18.16 | +0.15 | 471 |
| 20261231/16 | 29 | 12 | 2.89 | 2.34 | 5.23 | 3.46 | -0.22 | 308 |
| 20261231/17 | 31 | 11 | 4.91 | -11.27 | -6.37 | -9.03 | +0.67 | 423 |
| 20261231/18 | 27 | 18 | 5.70 | -1.74 | 3.95 | 1.47 | -0.09 | 383 |
| 20261231/19 | 28 | 18 | 10.15 | -4.09 | 6.05 | -0.43 | +0.52 | 394 |
| 20261231/20 | 23 | 15 | 9.85 | -31.16 | -21.31 | -27.65 | +0.89 | 356 |
| 20261231/21 | 23 | 19 | 8.31 | -19.84 | -11.54 | -16.63 | +0.34 | 424 |
| 20261231/21 | 22 | 4 | 1.56 | -5.85 | -4.29 | -5.29 | +0.17 | 413 |
| 20261231/22 | 23 | 21 | 7.76 | 0.99 | 8.75 | 3.87 | -0.02 | 372 |
| 20261231/23 | 24 | 106 | 23.95 | 29.61 | 53.56 | 38.79 | +1.37 | 365 |
| 20270101/00 | 24 | 48 | 14.99 | -114.68 | -99.69 | -108.75 | -3.00 | 234 |
| 20270101/01 | 26 | 15 | 11.99 | 5.58 | 17.57 | 9.87 | +0.40 | 318 |
| 20270101/02 | 26 | 28 | 4.79 | -41.23 | -36.43 | -39.54 | -2.83 | 296 |
| 20270101/03 | 26 | 2 | 2.41 | -2.00 | 0.42 | -1.13 | +0.50 | 325 |
| 20270101/09 | 23 | 5 | 1.01 | -18.91 | -17.91 | -18.57 | -0.62 | 371 |
| 20270101/10 | 24 | 29 | 8.63 | -3.79 | 4.84 | -0.34 | +0.25 | 499 |
| 20270101/11 | 25 | 33 | 7.91 | 12.12 | 20.03 | 14.59 | -0.43 | 419 |
| 20270101/12 | 26 | 14 | 3.42 | 3.28 | 6.70 | 4.53 | +0.93 | 281 |
| 20270101/13 | 29 | 28 | 5.15 | 9.16 | 14.31 | 11.02 | +0.23 | 313 |
| 20270101/14 | 28 | 20 | 8.97 | 8.95 | 17.91 | 12.24 | +0.63 | 284 |
| 20270101/15 | 28 | 4 | 3.98 | 3.71 | 7.68 | 5.18 | +0.04 | 382 |
| 20270101/15 | 26 | 17 | 5.96 | 5.86 | 11.82 | 8.08 | +0.17 | 427 |
| 20270101/16 | 28 | 21 | 11.04 | 3.28 | 14.32 | 7.46 | +0.29 | 309 |
| 20270101/17 | 27 | 34 | 10.73 | -2.66 | 8.07 | 1.44 | +0.46 | 372 |
| 20270101/18 | 28 | 75 | 9.89 | -13.99 | -4.10 | -10.14 | +0.16 | 398 |
| 20270101/19 | 28 | 69 | 8.68 | -1.87 | 6.81 | 1.31 | -0.33 | 382 |
| 20270101/20 | 27 | 80 | 5.45 | 36.54 | 41.99 | 38.57 | -0.05 | 326 |
| 20270101/20 | 27 | 38 | 3.97 | -7.00 | -3.04 | -5.43 | +0.00 | 248 |
| 20270101/21 | 27 | 182 | 12.17 | 83.58 | 95.75 | 88.04 | +0.05 | 426 |
| 20270101/22 | 25 | 231 | 9.27 | -82.32 | -73.04 | -78.91 | +0.22 | 270 |
| 20270101/23 | 21 | 3 | 3.93 | -0.53 | 3.40 | 1.33 | +0.47 | 298 |
| 20270102/00 | 19 | 12 | 1.66 | -4.36 | -2.70 | -3.70 | -2.62 | 306 |
| 20270102/01 | 19 | 2 | 2.72 | -3.17 | -0.45 | -2.00 | -2.00 | 358 |
| 20270102/02 | 20 | 2 | 0.47 | 1.85 | 2.33 | 2.06 | +2.70 | 377 |
| 20270102/02 | 21 | 12 | 2.12 | 0.90 | 3.02 | 1.78 | -0.63 | 347 |
| 20270102/03 | 23 | 8 | 3.53 | -41.09 | -37.57 | -39.59 | -0.52 | 275 |
| 20270102/04 | 23 | 7 | 3.02 | 18.06 | 21.08 | 19.34 | -0.42 | 351 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 2, 2027? | 4.18 | -55.24 | -51.06 |
| US x Iran effective ceasefire continues through January 31, 2027? | 0.45 | -48.72 | -48.28 |
| US x Iran effective ceasefire continues through January 3, 2027? | 6.99 | -54.66 | -47.67 |
| Next Grok Model (4.8+) released by January 7, 2027? | 6.33 | -44.24 | -37.91 |
| Will the Ornn H200 Index be between $4.50 and $5.00 on December 31, 2026? | 5.37 | -39.34 | -33.97 |
| Will Trump veto the chip export bill? | 14.20 | -47.90 | -33.70 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.07 | -47.33 | -31.26 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.58 | -38.05 | -25.47 |
| Will 4 Jensen Huang affairs be reported by December 31? | 30.72 | 10.82 | 41.54 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.07 | 9.32 | 42.39 |
| O/U 7.5 Rounds | 28.67 | 17.40 | 46.07 |
| Israel x Iran ceasefire continues through January 4, 2027? | 24.74 | 24.20 | 48.93 |
| Israel x Iran ceasefire continues through January 1, 2027? | 25.27 | 24.39 | 49.66 |
| Will Jake Paul win by decision? | 7.15 | 44.96 | 52.10 |
| Israel x Iran ceasefire continues through January 2, 2027? | 48.97 | 36.91 | 85.89 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 53.07 | 69.43 | 122.51 |