# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 64 (55.1 h of data).
- **Reward:** $284.22 (pessimistic $123.80, optimistic $411.84).
- **Fill PnL** (marked to mid): $-241.67 on 596 fills, $12,159 traded.
- **Net:** $42.56, pessimistic $-117.86. That is about $19 per day (pessimistic $-51).
- **Hours with a positive net:** 32 of 64.

- **Open inventory now:** $307.82 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $12.19, pessimistic $-148.23. Inventory at liquidation $277.45 against $307.82 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +4.26% (pessimistic -11.79%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $114.24 (pessimistic $49.73, optimistic $170.59).
- **Fill PnL** (marked to mid): $-206.46 on 235 fills, $4,397 traded.
- **Net:** $-92.22, pessimistic $-156.73. That is about $-106 per day (pessimistic $-181).
- **Hours with a positive net:** 8 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/11 | 7 | 4 | 2.51 | 2.74 | 5.24 | 3.84 | +0.05 | 357 |
| 20261221/12 | 10 | 3 | 2.83 | -1.76 | 1.07 | -0.62 | +0.02 | 311 |
| 20261221/13 | 9 | 10 | 4.56 | 3.37 | 7.93 | 5.30 | -3.58 | 356 |
| 20261221/14 | 9 | 9 | 4.42 | -7.25 | -2.83 | -5.52 | -1.79 | 505 |
| 20261221/15 | 8 | 4 | 3.35 | -5.04 | -1.69 | -3.63 | -5.23 | 477 |
| 20261221/15 | 9 | 0 | 1.63 | -0.53 | 1.10 | 0.13 | +nan | 476 |
| 20261221/16 | 11 | 10 | 4.60 | -21.84 | -17.24 | -19.89 | -2.71 | 399 |
| 20261221/17 | 12 | 2 | 5.16 | -22.12 | -16.96 | -19.96 | -20.83 | 421 |
| 20261221/18 | 11 | 4 | 4.02 | 14.25 | 18.27 | 15.92 | +2.25 | 280 |
| 20261221/19 | 12 | 11 | 3.09 | 5.31 | 8.40 | 6.64 | +1.05 | 471 |
| 20261221/20 | 10 | 15 | 4.93 | 9.35 | 14.29 | 11.32 | -0.91 | 416 |
| 20261221/23 | 10 | 3 | 5.32 | 25.79 | 31.11 | 27.73 | +0.12 | 323 |
| 20261222/00 | 9 | 3 | 3.98 | -9.24 | -5.25 | -7.66 | -0.08 | 284 |
| 20261222/01 | 11 | 10 | 4.97 | -3.24 | 1.74 | -1.30 | -1.97 | 300 |
| 20261222/02 | 11 | 9 | 4.45 | 8.23 | 12.68 | 10.05 | -0.00 | 357 |
| 20261222/03 | 11 | 6 | 5.90 | 0.83 | 6.73 | 3.65 | +0.93 | 332 |
| 20261222/04 | 10 | 7 | 4.35 | -8.47 | -4.12 | -6.97 | -3.53 | 468 |
| 20261222/04 | 8 | 4 | 1.80 | 19.40 | 21.20 | 20.16 | +0.29 | 365 |
| 20261222/05 | 10 | 33 | 5.38 | -43.74 | -38.37 | -41.49 | -3.04 | 255 |
| 20261222/06 | 11 | 18 | 9.26 | 0.67 | 9.93 | 4.83 | +0.24 | 365 |
| 20261222/07 | 10 | 3 | 4.88 | -19.47 | -14.59 | -17.58 | -1.50 | 381 |
| 20261222/08 | 12 | 9 | 5.07 | -15.05 | -9.98 | -13.11 | -2.45 | 449 |
| 20261222/09 | 9 | 5 | 3.59 | 26.15 | 29.74 | 27.41 | -1.45 | 308 |
| 20261222/10 | 10 | 3 | 1.01 | -1.07 | -0.06 | -0.64 | -0.12 | 435 |
| 20261222/10 | 10 | 4 | 4.09 | -11.15 | -7.06 | -9.58 | -0.52 | 467 |
| 20261222/11 | 7 | 2 | 4.56 | 2.67 | 7.23 | 4.45 | -3.10 | 301 |
| 20261222/12 | 10 | 18 | 6.12 | -28.87 | -22.76 | -26.15 | -2.54 | 546 |
| 20261222/13 | 10 | 15 | 3.84 | -34.03 | -30.19 | -32.12 | +1.27 | 351 |
| 20261222/14 | 14 | 13 | 5.56 | 3.74 | 9.30 | 6.46 | -1.36 | 464 |
| 20261222/15 | 12 | 0 | 3.49 | 7.00 | 10.49 | 8.44 | +nan | 471 |
| 20261222/15 | 11 | 14 | 2.44 | -17.15 | -14.71 | -16.20 | -2.52 | 592 |
| 20261222/16 | 13 | 30 | 5.23 | 4.40 | 9.63 | 6.76 | -1.28 | 334 |
| 20261222/17 | 16 | 13 | 8.29 | 6.01 | 14.31 | 10.15 | +0.50 | 310 |
| 20261222/18 | 17 | 6 | 6.79 | -13.58 | -6.78 | -10.69 | -1.43 | 315 |
| 20261222/19 | 16 | 25 | 7.72 | -27.19 | -19.47 | -24.12 | -3.19 | 322 |
| 20261222/20 | 15 | 7 | 5.58 | 3.57 | 9.15 | 5.98 | +0.56 | 283 |
| 20261222/20 | 17 | 3 | 0.17 | -3.50 | -3.33 | -3.43 | -4.00 | 286 |
| 20261222/21 | 0 | 0 | 0.00 | -17.42 | -17.42 | -17.42 | +nan | 269 |
| 20261222/21 | 15 | 11 | 5.60 | -11.39 | -5.79 | -9.18 | -0.25 | 507 |
| 20261222/22 | 14 | 10 | 4.30 | -4.30 | -0.01 | -2.53 | -0.85 | 433 |
| 20261222/23 | 14 | 11 | 5.44 | 12.21 | 17.65 | 15.08 | -2.13 | 472 |
| 20261223/00 | 14 | 3 | 3.82 | 0.67 | 4.49 | 2.36 | +1.53 | 444 |
| 20261223/01 | 14 | 6 | 6.35 | -8.20 | -1.85 | -5.52 | -2.44 | 385 |
| 20261223/02 | 15 | 4 | 4.20 | -7.74 | -3.53 | -5.92 | -1.48 | 372 |
| 20261223/03 | 15 | 0 | 2.53 | -6.12 | -3.59 | -5.00 | +nan | 366 |
| 20261223/04 | 14 | 8 | 4.58 | -15.60 | -11.02 | -13.75 | -0.92 | 356 |
| 20261223/05 | 13 | 8 | 6.30 | -27.23 | -20.94 | -24.52 | -0.76 | 344 |
| 20261223/06 | 16 | 24 | 7.25 | -13.27 | -6.01 | -10.28 | -1.68 | 308 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.37 | -36.62 | -30.25 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 22.89 | -47.57 | -24.69 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.97 | -23.94 | -19.98 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 22.23 | -38.25 | -16.01 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.62 | -26.89 | -14.27 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.63 | -14.74 | -9.11 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 4.35 | -13.00 | -8.65 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between 0.1% and 0.3%? | 2.83 | -8.00 | -5.17 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.98 | 0.80 | 4.78 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.87 | 2.11 | 5.98 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 7.33 | 0.00 | 7.33 |
| O/U 7.5 Rounds | 7.72 | 0.00 | 7.72 |
| Liu Guoliang purged by March 31, 2027? | 2.86 | 5.20 | 8.06 |
| Will 4 Jensen Huang affairs be reported by December 31? | 9.27 | 0.46 | 9.73 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 19.80 | 16.91 | 36.71 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |