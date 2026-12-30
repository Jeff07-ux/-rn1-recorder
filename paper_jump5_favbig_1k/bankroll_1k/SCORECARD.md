# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 239 (206.1 h of data).
- **Reward:** $874.64 (pessimistic $368.78, optimistic $1,224.54).
- **Fill PnL** (marked to mid): $-345.10 on 2,346 fills, $42,623 traded.
- **Net:** $529.54, pessimistic $23.68. That is about $62 per day (pessimistic $3).
- **Hours with a positive net:** 156 of 239.

- **Open inventory now:** $392.32 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $521.95, pessimistic $16.09. Inventory at liquidation $384.73 against $392.32 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +52.95% (pessimistic +2.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $49.03 (pessimistic $17.76, optimistic $70.29).
- **Fill PnL** (marked to mid): $-1.01 on 124 fills, $3,081 traded.
- **Net:** $48.02, pessimistic $16.75. That is about $56 per day (pessimistic $20).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261229/10 | 26 | 1 | 3.41 | -3.05 | 0.37 | -1.66 | +0.50 | 406 |
| 20261229/11 | 25 | 6 | 1.23 | 1.18 | 2.41 | 1.69 | -1.64 | 447 |
| 20261229/18 | 18 | 15 | 1.54 | 19.74 | 21.29 | 20.30 | +0.53 | 565 |
| 20261229/19 | 20 | 9 | 1.87 | -8.66 | -6.78 | -7.98 | -0.19 | 536 |
| 20261229/20 | 22 | 9 | 3.06 | -5.88 | -2.82 | -4.51 | -0.98 | 409 |
| 20261229/21 | 22 | 2 | 1.45 | 0.40 | 1.85 | 0.94 | +0.00 | 408 |
| 20261229/22 | 21 | 2 | 1.65 | 0.10 | 1.75 | 0.69 | +2.50 | 411 |
| 20261229/23 | 21 | 3 | 0.61 | -10.25 | -9.64 | -10.06 | +0.00 | 405 |
| 20261229/23 | 21 | 1 | 0.93 | 1.24 | 2.17 | 1.60 | +1.50 | 409 |
| 20261230/00 | 20 | 3 | 2.36 | -9.19 | -6.83 | -8.16 | -4.85 | 408 |
| 20261230/01 | 20 | 19 | 3.01 | 3.04 | 6.06 | 3.89 | -0.37 | 383 |
| 20261230/02 | 21 | 6 | 1.84 | 2.20 | 4.04 | 2.83 | -0.52 | 349 |
| 20261230/03 | 21 | 1 | 2.64 | 1.32 | 3.96 | 2.31 | -0.50 | 270 |
| 20261230/04 | 24 | 6 | 3.04 | -0.75 | 2.29 | 0.40 | -1.84 | 331 |
| 20261230/04 | 22 | 0 | 0.08 | 0.00 | 0.08 | 0.03 | +nan | 331 |
| 20261230/05 | 22 | 3 | 1.81 | 0.17 | 1.98 | 0.87 | -1.75 | 332 |
| 20261230/06 | 22 | 1 | 3.01 | -0.01 | 3.00 | 1.07 | +1.50 | 369 |
| 20261230/07 | 22 | 2 | 2.40 | 3.61 | 6.01 | 4.17 | +0.50 | 318 |
| 20261230/08 | 23 | 6 | 4.23 | 2.20 | 6.42 | 4.01 | +0.18 | 285 |
| 20261230/09 | 24 | 0 | 1.89 | 0.18 | 2.06 | 0.76 | +nan | 285 |
| 20261230/10 | 23 | 1 | 0.73 | 1.51 | 2.24 | 1.74 | -0.50 | 260 |
| 20261230/10 | 23 | 5 | 1.04 | 1.17 | 2.21 | 1.49 | +0.34 | 267 |
| 20261230/11 | 24 | 5 | 2.56 | -1.45 | 1.11 | -0.56 | -3.19 | 282 |
| 20261230/12 | 23 | 12 | 3.51 | 2.98 | 6.49 | 4.25 | -0.09 | 375 |
| 20261230/13 | 20 | 7 | 2.54 | -5.85 | -3.31 | -5.04 | -2.67 | 392 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| McEntee's Republican nomination odds hit 12% by March 31? | 3.48 | -31.00 | -27.52 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.65 | -28.28 | -24.64 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.48 | -23.50 | -20.02 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.76 | -28.65 | -17.89 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 3.20 | -20.66 | -17.46 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.36 | -28.59 | -16.23 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.49 | -17.00 | -15.51 |
| US strike on Cuba by December 31? | 6.63 | -21.74 | -15.11 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 40.25 | -8.86 | 31.39 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 12.45 | 19.52 | 31.96 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.23 | 25.90 | 44.13 |
| O/U 7.5 Rounds | 27.52 | 17.40 | 44.92 |
| Will 4 Jensen Huang affairs be reported by December 31? | 24.53 | 25.47 | 50.00 |
| Will Trump veto the chip export bill? | 32.18 | 32.96 | 65.14 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.44 | 34.97 | 66.41 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |