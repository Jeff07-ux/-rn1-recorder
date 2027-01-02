# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 300 (259.2 h of data).
- **Reward:** $1,231.94 (pessimistic $500.89, optimistic $1,741.32).
- **Fill PnL** (marked to mid): $-892.84 on 4,033 fills, $81,815 traded.
- **Net:** $339.10, pessimistic $-391.95. That is about $31 per day (pessimistic $-36).
- **Hours with a positive net:** 181 of 300.

- **Open inventory now:** $352.35 across 33 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $320.67, pessimistic $-410.38. Inventory at liquidation $333.92 against $352.35 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +33.91% (pessimistic -39.19%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $197.19 (pessimistic $74.44, optimistic $285.08).
- **Fill PnL** (marked to mid): $-135.03 on 1,160 fills, $25,625 traded.
- **Net:** $62.16, pessimistic $-60.59. That is about $72 per day (pessimistic $-70).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/02 | 21 | 17 | 3.57 | 2.67 | 6.24 | 4.30 | +0.15 | 241 |
| 20261231/03 | 21 | 8 | 4.66 | 5.89 | 10.56 | 7.99 | +0.39 | 260 |
| 20261231/04 | 22 | 20 | 13.47 | 11.47 | 24.93 | 16.95 | -0.04 | 289 |
| 20261231/05 | 21 | 42 | 9.50 | -1.30 | 8.20 | 2.80 | +0.25 | 394 |
| 20261231/05 | 21 | 13 | 14.85 | 5.29 | 20.15 | 12.31 | +0.50 | 373 |
| 20261231/06 | 20 | 25 | 21.06 | 22.00 | 43.07 | 31.59 | -0.60 | 486 |
| 20261231/07 | 20 | 26 | 11.36 | -25.93 | -14.57 | -21.50 | -1.38 | 486 |
| 20261231/08 | 21 | 17 | 3.63 | 3.81 | 7.44 | 5.11 | -0.59 | 435 |
| 20261231/09 | 21 | 28 | 7.11 | 15.03 | 22.14 | 17.60 | +0.47 | 434 |
| 20261231/10 | 21 | 26 | 5.50 | -29.77 | -24.27 | -27.70 | -0.23 | 432 |
| 20261231/11 | 23 | 25 | 6.32 | -9.27 | -2.95 | -6.89 | -0.87 | 472 |
| 20261231/12 | 23 | 50 | 4.14 | -5.21 | -1.08 | -3.68 | -0.75 | 386 |
| 20261231/13 | 25 | 15 | 5.42 | -13.28 | -7.87 | -11.43 | -1.05 | 312 |
| 20261231/14 | 25 | 1 | 4.37 | 0.17 | 4.54 | 1.78 | +0.50 | 367 |
| 20261231/15 | 26 | 7 | 2.80 | 8.59 | 11.39 | 9.48 | +2.10 | 505 |
| 20261231/16 | 24 | 1 | 1.91 | -17.32 | -15.42 | -16.72 | +2.00 | 479 |
| 20261231/16 | 27 | 3 | 1.89 | 0.38 | 2.28 | 1.03 | +0.51 | 495 |
| 20261231/17 | 27 | 11 | 4.61 | -9.02 | -4.41 | -7.03 | -2.24 | 557 |
| 20261231/18 | 25 | 22 | 5.55 | -13.06 | -7.51 | -10.48 | -0.36 | 477 |
| 20261231/19 | 24 | 30 | 6.86 | -5.00 | 1.86 | -2.57 | -0.93 | 510 |
| 20261231/20 | 23 | 16 | 5.39 | -42.86 | -37.48 | -40.85 | -1.25 | 469 |
| 20261231/21 | 24 | 46 | 9.06 | -17.87 | -8.81 | -14.07 | +0.21 | 446 |
| 20261231/21 | 23 | 5 | 1.13 | -8.13 | -6.99 | -7.71 | +0.31 | 472 |
| 20261231/22 | 24 | 10 | 7.03 | -3.60 | 3.42 | -1.06 | +0.10 | 405 |
| 20261231/23 | 24 | 83 | 20.06 | 36.73 | 56.80 | 44.51 | +1.13 | 469 |
| 20270101/00 | 25 | 18 | 9.27 | -24.84 | -15.58 | -21.29 | -2.32 | 257 |
| 20270101/01 | 27 | 20 | 13.46 | 15.81 | 29.27 | 20.90 | -0.99 | 284 |
| 20270101/02 | 27 | 15 | 11.31 | -19.34 | -8.03 | -14.81 | -0.68 | 370 |
| 20270101/03 | 26 | 7 | 4.08 | -3.04 | 1.04 | -1.49 | -1.62 | 421 |
| 20270101/09 | 25 | 5 | 0.91 | -30.36 | -29.45 | -30.06 | -0.74 | 463 |
| 20270101/10 | 24 | 40 | 5.26 | -6.33 | -1.07 | -4.42 | -0.21 | 377 |
| 20270101/11 | 25 | 10 | 4.44 | 2.61 | 7.05 | 3.93 | -0.34 | 359 |
| 20270101/12 | 28 | 7 | 5.07 | -1.09 | 3.98 | 0.76 | -0.23 | 417 |
| 20270101/13 | 26 | 17 | 6.89 | -5.01 | 1.88 | -2.68 | -1.45 | 345 |
| 20270101/14 | 27 | 14 | 8.29 | -0.04 | 8.25 | 2.83 | +0.46 | 399 |
| 20270101/15 | 26 | 16 | 4.96 | 9.87 | 14.83 | 11.76 | +0.14 | 364 |
| 20270101/15 | 28 | 21 | 7.53 | 9.18 | 16.71 | 12.11 | -0.52 | 457 |
| 20270101/16 | 27 | 41 | 13.88 | 8.40 | 22.28 | 13.70 | +0.16 | 373 |
| 20270101/17 | 27 | 22 | 9.74 | -0.52 | 9.23 | 3.28 | -0.01 | 347 |
| 20270101/18 | 28 | 66 | 15.16 | 3.84 | 19.00 | 9.76 | -0.05 | 455 |
| 20270101/19 | 27 | 63 | 10.40 | 2.41 | 12.81 | 6.26 | -0.22 | 290 |
| 20270101/20 | 27 | 101 | 9.78 | -37.77 | -27.98 | -34.09 | -0.15 | 307 |
| 20270101/20 | 28 | 68 | 4.01 | -8.61 | -4.61 | -7.10 | +0.37 | 316 |
| 20270101/21 | 28 | 193 | 13.86 | -0.76 | 13.10 | 4.44 | -0.33 | 410 |
| 20270101/22 | 28 | 310 | 9.90 | -48.52 | -38.62 | -45.02 | +0.07 | 167 |
| 20270101/23 | 22 | 4 | 3.60 | -1.17 | 2.43 | 0.38 | +0.48 | 202 |
| 20270102/00 | 19 | 14 | 1.91 | -14.58 | -12.68 | -13.84 | -3.21 | 385 |
| 20270102/01 | 20 | 5 | 3.43 | -21.91 | -18.48 | -20.41 | -0.94 | 352 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Ornn H200 Index be between $4.50 and $5.00 on December 31, 2026? | 5.50 | -47.81 | -42.31 |
| US x Iran effective ceasefire continues through January 8, 2027? | 13.30 | -43.18 | -29.88 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.62 | -32.00 | -29.38 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.94 | -30.40 | -26.46 |
| US x Iran effective ceasefire continues through January 31, 2027? | 12.05 | -38.17 | -26.12 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.38 | -28.28 | -24.90 |
| US x Iran effective ceasefire continues through January 3, 2027? | 4.56 | -28.40 | -23.83 |
| Democratic 2028 presidential odds up or down this week? | 9.88 | -33.00 | -23.12 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 13.89 | 20.18 | 34.07 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| Israel x Iran ceasefire continues through January 1, 2027? | 12.02 | 26.67 | 38.69 |
| O/U 7.5 Rounds | 26.34 | 17.40 | 43.74 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.73 | 16.15 | 49.88 |
| Israel x Iran ceasefire continues through January 31, 2027? | 26.33 | 28.71 | 55.03 |
| Israel x Iran ceasefire continues through January 2, 2027? | 24.04 | 36.93 | 60.97 |
| Will 4 Jensen Huang affairs be reported by December 31? | 26.12 | 41.62 | 67.74 |