# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 279 (240.9 h of data).
- **Reward:** $1,098.01 (pessimistic $456.87, optimistic $1,520.35).
- **Fill PnL** (marked to mid): $-481.26 on 3,169 fills, $60,063 traded.
- **Net:** $616.75, pessimistic $-24.39. That is about $61 per day (pessimistic $-2).
- **Hours with a positive net:** 182 of 279.

- **Open inventory now:** $296.05 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $602.74, pessimistic $-38.40. Inventory at liquidation $282.04 against $296.05 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +61.68% (pessimistic -2.44%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 24 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.5 h of data).
- **Reward:** $154.61 (pessimistic $57.99, optimistic $207.32).
- **Fill PnL** (marked to mid): $-65.59 on 586 fills, $12,682 traded.
- **Net:** $89.02, pessimistic $-7.60. That is about $99 per day (pessimistic $-8).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/07 | 22 | 2 | 2.40 | 3.61 | 6.01 | 4.17 | +0.50 | 318 |
| 20261230/08 | 23 | 6 | 4.23 | 2.20 | 6.42 | 4.01 | +0.18 | 285 |
| 20261230/09 | 24 | 0 | 1.89 | 0.18 | 2.06 | 0.76 | +nan | 285 |
| 20261230/10 | 23 | 1 | 0.73 | 1.51 | 2.24 | 1.74 | -0.50 | 260 |
| 20261230/10 | 23 | 5 | 1.04 | 1.17 | 2.21 | 1.49 | +0.34 | 267 |
| 20261230/11 | 24 | 5 | 2.56 | -1.45 | 1.11 | -0.56 | -3.19 | 282 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Ornn H200 Index be between $4.50 and $5.00 on December 31, 2026? | 6.88 | -47.81 | -40.93 |
| US x Cuba effective ceasefire continues through January 5, 2027? | 4.86 | -40.54 | -35.68 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.48 | -31.00 | -27.52 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.65 | -28.28 | -24.64 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.48 | -23.50 | -20.02 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.76 | -28.65 | -17.89 |
| Next Grok Model (4.8+) released by January 7, 2027? | 8.79 | -26.47 | -17.68 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 3.20 | -20.66 | -17.46 |
| US x Iran effective ceasefire continues through January 8, 2027? | 12.12 | 24.47 | 36.59 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.23 | 25.90 | 44.13 |
| O/U 7.5 Rounds | 27.52 | 17.40 | 44.92 |
| Israel x Iran ceasefire continues through January 2, 2027? | 27.19 | 27.81 | 55.00 |
| Will Trump veto the chip export bill? | 32.18 | 32.96 | 65.14 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.44 | 34.97 | 66.41 |
| Israel x Iran ceasefire continues through January 31, 2027? | 15.53 | 53.97 | 69.50 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |