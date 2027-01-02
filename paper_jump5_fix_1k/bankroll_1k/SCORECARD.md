# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 316 (272.5 h of data).
- **Reward:** $1,532.12 (pessimistic $629.56, optimistic $2,126.43).
- **Fill PnL** (marked to mid): $-831.49 on 4,458 fills, $92,947 traded.
- **Net:** $700.63, pessimistic $-201.93. That is about $62 per day (pessimistic $-18).
- **Hours with a positive net:** 193 of 316.

- **Open inventory now:** $450.46 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $681.73, pessimistic $-220.83. Inventory at liquidation $431.56 against $450.46 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +70.06% (pessimistic -20.19%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $162.53 (pessimistic $62.74, optimistic $239.36).
- **Fill PnL** (marked to mid): $39.98 on 1,256 fills, $28,909 traded.
- **Net:** $202.51, pessimistic $102.72. That is about $238 per day (pessimistic $121).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/07 | 18 | 18 | 13.54 | -34.36 | -20.81 | -28.79 | -0.45 | 425 |
| 20261231/08 | 20 | 16 | 3.96 | -0.12 | 3.84 | 1.28 | -0.23 | 506 |
| 20261231/09 | 20 | 37 | 6.68 | -10.28 | -3.59 | -7.89 | -0.36 | 443 |
| 20261231/10 | 19 | 19 | 6.22 | -21.38 | -15.16 | -19.12 | -0.85 | 329 |
| 20261231/11 | 0 | 0 | 0.00 | -0.24 | -0.24 | -0.24 | +nan | 299 |
| 20261231/11 | 25 | 7 | 5.28 | 2.22 | 7.50 | 4.50 | -0.16 | 305 |
| 20261231/12 | 24 | 19 | 3.52 | 5.29 | 8.80 | 6.72 | +0.24 | 222 |
| 20261231/13 | 26 | 11 | 4.69 | 7.51 | 12.20 | 9.18 | -1.88 | 214 |
| 20261231/14 | 26 | 4 | 5.61 | 4.86 | 10.46 | 6.90 | -1.91 | 207 |
| 20261231/15 | 27 | 31 | 5.73 | 10.37 | 16.10 | 12.56 | -0.22 | 444 |
| 20261231/16 | 26 | 14 | 2.41 | -25.49 | -23.08 | -24.48 | -0.83 | 484 |
| 20261231/16 | 29 | 11 | 3.93 | 4.99 | 8.92 | 6.85 | -0.12 | 363 |
| 20261231/17 | 30 | 52 | 8.88 | -6.60 | 2.28 | -1.86 | -0.06 | 497 |
| 20261231/18 | 29 | 20 | 9.36 | 0.91 | 10.27 | 5.69 | -0.68 | 477 |
| 20261231/19 | 25 | 23 | 15.21 | -11.14 | 4.07 | -5.61 | -1.93 | 548 |
| 20261231/20 | 23 | 46 | 12.84 | -38.45 | -25.61 | -33.71 | -1.01 | 345 |
| 20261231/21 | 24 | 34 | 16.00 | -6.66 | 9.34 | -0.27 | -0.30 | 508 |
| 20261231/21 | 23 | 9 | 1.76 | -18.85 | -17.10 | -18.18 | -2.45 | 489 |
| 20261231/22 | 24 | 30 | 13.19 | 1.55 | 14.74 | 6.39 | -0.05 | 411 |
| 20261231/23 | 25 | 56 | 22.93 | 9.73 | 32.65 | 19.01 | +0.68 | 344 |
| 20270101/00 | 26 | 46 | 21.65 | -93.10 | -71.44 | -84.42 | -2.65 | 320 |
| 20270101/01 | 27 | 21 | 11.14 | 4.97 | 16.11 | 8.95 | -0.51 | 188 |
| 20270101/02 | 27 | 6 | 5.86 | -11.08 | -5.21 | -8.91 | +0.60 | 221 |
| 20270101/03 | 26 | 3 | 3.07 | 1.85 | 4.92 | 2.98 | -1.00 | 210 |
| 20270101/09 | 21 | 6 | 1.15 | -4.74 | -3.59 | -4.36 | -0.87 | 322 |
| 20270101/10 | 21 | 28 | 7.07 | -4.02 | 3.06 | -1.14 | +0.25 | 412 |
| 20270101/11 | 22 | 8 | 4.92 | 15.75 | 20.67 | 17.15 | -1.14 | 354 |
| 20270101/12 | 23 | 10 | 2.68 | 6.44 | 9.12 | 7.45 | +0.99 | 330 |
| 20270101/13 | 25 | 19 | 5.18 | 9.33 | 14.51 | 11.28 | -0.63 | 373 |
| 20270101/14 | 25 | 22 | 10.98 | 15.75 | 26.73 | 19.90 | +0.27 | 282 |
| 20270101/15 | 25 | 4 | 3.96 | 6.86 | 10.81 | 8.32 | -0.24 | 327 |
| 20270101/15 | 23 | 8 | 4.86 | 2.10 | 6.96 | 3.79 | +0.15 | 352 |
| 20270101/16 | 26 | 29 | 11.76 | 9.61 | 21.37 | 14.33 | +0.49 | 417 |
| 20270101/17 | 24 | 31 | 10.03 | 0.41 | 10.44 | 4.24 | -0.08 | 321 |
| 20270101/18 | 25 | 99 | 13.05 | 1.97 | 15.02 | 6.99 | +0.15 | 446 |
| 20270101/19 | 24 | 100 | 9.18 | 2.53 | 11.71 | 5.95 | -0.41 | 316 |
| 20270101/20 | 23 | 127 | 7.04 | 4.91 | 11.94 | 7.60 | -0.11 | 416 |
| 20270101/20 | 23 | 101 | 4.94 | -1.05 | 3.90 | 0.86 | -0.04 | 378 |
| 20270101/21 | 23 | 187 | 19.07 | 19.61 | 38.68 | 26.81 | -0.13 | 458 |
| 20270101/22 | 22 | 409 | 13.99 | -18.55 | -4.56 | -13.12 | +0.11 | 232 |
| 20270101/23 | 15 | 8 | 9.06 | -23.22 | -14.16 | -19.42 | -2.64 | 264 |
| 20270102/00 | 18 | 17 | 2.25 | -5.41 | -3.16 | -4.43 | -3.27 | 381 |
| 20270102/01 | 15 | 15 | 6.96 | -24.25 | -17.30 | -21.46 | -0.57 | 246 |
| 20270102/02 | 17 | 3 | 0.74 | 16.32 | 17.06 | 16.61 | -0.00 | 294 |
| 20270102/02 | 17 | 6 | 2.14 | 0.52 | 2.66 | 1.40 | +0.54 | 296 |
| 20270102/03 | 20 | 5 | 3.82 | 10.71 | 14.53 | 12.21 | -0.44 | 315 |
| 20270102/04 | 19 | 7 | 3.92 | 0.90 | 4.82 | 2.60 | +0.78 | 290 |
| 20270102/05 | 21 | 7 | 3.79 | -2.51 | 1.28 | -0.84 | +0.52 | 450 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 8, 2027? | 8.55 | -63.77 | -55.22 |
| US x Iran effective ceasefire continues through January 3, 2027? | 1.86 | -34.43 | -32.58 |
| Democratic 2028 presidential odds up or down this week? | 12.72 | -44.00 | -31.28 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.95 | -32.00 | -30.05 |
| Will Doumbe win by KO/TKO/DQ? | 11.95 | -32.71 | -20.76 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.45 | -28.28 | -19.83 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 4.10 | -23.92 | -19.82 |
| US x Iran effective ceasefire continues through January 2, 2027? | 5.04 | -24.80 | -19.76 |
| US x Cuba effective ceasefire continues through January 8, 2027? | 20.56 | 31.77 | 52.32 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.49 | 19.07 | 52.57 |
| Israel x Iran ceasefire continues through January 3, 2027? | 16.09 | 37.46 | 53.55 |
| O/U 7.5 Rounds | 27.01 | 26.71 | 53.72 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 51.57 | 9.91 | 61.48 |
| Israel x Iran ceasefire continues through January 1, 2027? | 28.09 | 34.15 | 62.24 |
| Israel x Iran ceasefire continues through January 31, 2027? | 26.53 | 53.93 | 80.45 |
| Israel x Iran ceasefire continues through January 2, 2027? | 49.47 | 46.04 | 95.51 |