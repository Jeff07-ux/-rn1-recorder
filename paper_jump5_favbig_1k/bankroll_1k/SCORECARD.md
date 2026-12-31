# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 259 (223.4 h of data).
- **Reward:** $963.06 (pessimistic $406.07, optimistic $1,339.01).
- **Fill PnL** (marked to mid): $-371.92 on 2,693 fills, $50,191 traded.
- **Net:** $591.14, pessimistic $34.15. That is about $64 per day (pessimistic $4).
- **Hours with a positive net:** 169 of 259.

- **Open inventory now:** $284.25 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $580.18, pessimistic $23.19. Inventory at liquidation $273.29 against $284.25 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +59.11% (pessimistic +3.42%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 25 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $98.07 (pessimistic $40.58, optimistic $126.46).
- **Fill PnL** (marked to mid): $-29.97 on 376 fills, $8,225 traded.
- **Net:** $68.10, pessimistic $10.61. That is about $78 per day (pessimistic $12).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Cuba effective ceasefire continues through January 5, 2027? | 4.86 | -40.54 | -35.68 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.48 | -31.00 | -27.52 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.65 | -28.28 | -24.64 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.48 | -23.50 | -20.02 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.76 | -28.65 | -17.89 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 3.20 | -20.66 | -17.46 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.36 | -28.59 | -16.23 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.49 | -17.00 | -15.51 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 12.63 | 19.52 | 32.14 |
| Will Magnus Carlsen win the 2026 FIDE World Blitz Open Championship? | 4.21 | 29.54 | 33.75 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.23 | 25.90 | 44.13 |
| O/U 7.5 Rounds | 27.52 | 17.40 | 44.92 |
| Will 4 Jensen Huang affairs be reported by December 31? | 26.42 | 29.35 | 55.77 |
| Will Trump veto the chip export bill? | 32.18 | 32.96 | 65.14 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.44 | 34.97 | 66.41 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |