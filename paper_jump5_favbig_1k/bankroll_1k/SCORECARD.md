# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 214 (184.6 h of data).
- **Reward:** $822.20 (pessimistic $349.63, optimistic $1,149.09).
- **Fill PnL** (marked to mid): $-341.04 on 2,221 fills, $39,497 traded.
- **Net:** $481.16, pessimistic $8.59. That is about $63 per day (pessimistic $1).
- **Hours with a positive net:** 136 of 214.

- **Open inventory now:** $365.11 across 22 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $469.79, pessimistic $-2.78. Inventory at liquidation $353.74 against $365.11 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +48.12% (pessimistic +0.86%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 25 markets with about $2,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $112.32 (pessimistic $44.83, optimistic $164.35).
- **Fill PnL** (marked to mid): $-53.70 on 294 fills, $5,152 traded.
- **Net:** $58.62, pessimistic $-8.87. That is about $68 per day (pessimistic $-10).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/11 | 21 | 36 | 3.57 | 17.64 | 21.21 | 19.19 | -0.30 | 306 |
| 20261227/12 | 22 | 28 | 8.72 | -4.04 | 4.68 | -0.43 | +0.10 | 445 |
| 20261227/13 | 24 | 60 | 5.60 | 4.01 | 9.61 | 6.03 | -0.09 | 286 |
| 20261227/14 | 24 | 30 | 13.00 | 17.23 | 30.23 | 23.86 | -0.12 | 472 |
| 20261227/15 | 23 | 42 | 3.77 | -0.07 | 3.69 | 1.41 | -0.82 | 269 |
| 20261227/15 | 24 | 20 | 5.46 | -6.94 | -1.48 | -4.61 | +1.59 | 311 |
| 20261227/16 | 24 | 37 | 17.82 | -0.34 | 17.48 | 9.75 | +0.64 | 301 |
| 20261227/17 | 25 | 41 | 14.37 | 17.02 | 31.39 | 24.53 | -1.16 | 294 |
| 20261227/18 | 25 | 52 | 9.39 | -89.72 | -80.33 | -85.87 | +0.93 | 214 |
| 20261227/19 | 25 | 14 | 1.47 | -9.45 | -7.97 | -8.84 | -2.55 | 201 |
| 20261227/20 | 25 | 10 | 1.52 | 11.19 | 12.71 | 11.73 | -2.44 | 201 |
| 20261227/20 | 23 | 2 | 0.71 | 1.09 | 1.79 | 1.37 | +0.79 | 216 |
| 20261227/21 | 25 | 5 | 2.05 | 3.53 | 5.57 | 4.32 | +1.17 | 174 |
| 20261227/22 | 25 | 10 | 3.50 | -4.82 | -1.32 | -3.53 | -2.33 | 291 |
| 20261227/23 | 24 | 10 | 1.58 | -3.05 | -1.48 | -2.41 | -1.00 | 326 |
| 20261228/00 | 23 | 16 | 1.79 | 1.43 | 3.22 | 2.09 | -0.57 | 289 |
| 20261228/01 | 23 | 4 | 1.92 | 8.87 | 10.79 | 9.56 | +1.28 | 311 |
| 20261228/02 | 23 | 2 | 0.60 | 1.16 | 1.76 | 1.42 | +2.00 | 293 |
| 20261228/08 | 20 | 42 | 6.02 | 16.27 | 22.28 | 18.28 | -0.85 | 240 |
| 20261228/09 | 22 | 13 | 5.46 | -3.89 | 1.57 | -1.92 | +0.07 | 374 |
| 20261228/10 | 22 | 28 | 4.45 | 27.37 | 31.82 | 28.82 | -0.09 | 390 |
| 20261228/11 | 23 | 19 | 13.07 | -3.12 | 9.95 | 1.41 | +0.08 | 383 |
| 20261228/12 | 23 | 31 | 10.07 | 15.59 | 25.66 | 19.68 | -0.46 | 330 |
| 20261228/13 | 23 | 12 | 3.16 | -0.03 | 3.13 | 0.87 | -0.12 | 502 |
| 20261228/13 | 22 | 6 | 0.27 | -0.26 | 0.01 | -0.16 | -2.31 | 540 |
| 20261228/14 | 24 | 27 | 1.67 | -15.76 | -14.10 | -15.13 | +0.94 | 419 |
| 20261228/15 | 25 | 20 | 2.21 | 19.05 | 21.26 | 19.89 | -1.73 | 440 |
| 20261228/16 | 27 | 34 | 3.41 | -20.33 | -16.93 | -19.00 | -1.69 | 468 |
| 20261228/17 | 27 | 17 | 5.89 | -8.81 | -2.92 | -6.53 | -2.81 | 430 |
| 20261228/18 | 29 | 8 | 7.18 | -8.85 | -1.66 | -5.66 | -1.95 | 436 |
| 20261228/19 | 27 | 1 | 0.68 | 4.36 | 5.04 | 4.62 | -2.50 | 421 |
| 20261228/19 | 27 | 14 | 9.72 | -0.46 | 9.26 | 3.84 | -0.61 | 462 |
| 20261228/20 | 24 | 16 | 4.51 | -2.04 | 2.47 | -0.19 | -0.73 | 593 |
| 20261228/21 | 26 | 13 | 5.71 | -8.55 | -2.84 | -6.10 | -1.81 | 404 |
| 20261228/22 | 23 | 9 | 6.14 | 2.50 | 8.64 | 5.01 | +0.36 | 399 |
| 20261228/23 | 22 | 27 | 5.51 | 5.71 | 11.22 | 8.08 | -4.11 | 542 |
| 20261229/00 | 19 | 2 | 1.27 | 2.05 | 3.32 | 2.48 | -0.45 | 452 |
| 20261229/00 | 21 | 1 | 0.97 | -1.48 | -0.51 | -1.15 | -3.00 | 368 |
| 20261229/01 | 22 | 8 | 3.80 | -1.79 | 2.01 | -0.27 | -1.19 | 170 |
| 20261229/02 | 24 | 17 | 5.06 | -12.99 | -7.93 | -11.00 | -1.71 | 225 |
| 20261229/03 | 22 | 4 | 4.54 | 5.12 | 9.65 | 6.81 | +0.56 | 218 |
| 20261229/04 | 26 | 24 | 18.26 | 11.69 | 29.95 | 19.18 | -0.28 | 502 |
| 20261229/05 | 24 | 3 | 8.61 | -1.99 | 6.62 | 1.18 | +0.85 | 498 |
| 20261229/05 | 25 | 0 | 0.15 | 0.32 | 0.47 | 0.38 | +nan | 499 |
| 20261229/06 | 25 | 7 | 4.26 | 3.03 | 7.29 | 4.71 | -0.75 | 473 |
| 20261229/07 | 25 | 30 | 5.77 | -8.03 | -2.26 | -6.12 | -0.29 | 303 |
| 20261229/08 | 25 | 4 | 4.37 | -2.91 | 1.45 | -1.25 | -1.12 | 305 |
| 20261229/09 | 25 | 2 | 2.34 | -13.24 | -10.90 | -12.49 | -1.13 | 365 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| McEntee's Republican nomination odds hit 12% by March 31? | 3.48 | -31.00 | -27.52 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.65 | -28.28 | -24.64 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.48 | -23.50 | -20.02 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.76 | -28.65 | -17.89 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 3.20 | -20.66 | -17.46 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.36 | -28.59 | -16.23 |
| US strike on Cuba by December 31? | 6.63 | -21.74 | -15.11 |
| Will Doumbe win by KO/TKO/DQ? | 12.42 | -27.28 | -14.86 |
| Will there be no next Grok model (4.8+) release by December 31, 2026? | 2.48 | 27.59 | 30.07 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 40.25 | -8.86 | 31.39 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.23 | 25.90 | 44.13 |
| O/U 7.5 Rounds | 27.52 | 17.40 | 44.92 |
| Will 4 Jensen Huang affairs be reported by December 31? | 22.41 | 26.06 | 48.47 |
| Will Trump veto the chip export bill? | 32.18 | 32.96 | 65.14 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.41 | 34.97 | 66.38 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |