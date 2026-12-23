# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 67 (58.1 h of data).
- **Reward:** $264.54 (pessimistic $111.44, optimistic $384.70).
- **Fill PnL** (marked to mid): $-227.39 on 589 fills, $11,869 traded.
- **Net:** $37.14, pessimistic $-115.96. That is about $15 per day (pessimistic $-48).
- **Hours with a positive net:** 33 of 67.

- **Open inventory now:** $486.59 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $24.49, pessimistic $-128.61. Inventory at liquidation $473.94 against $486.59 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +3.71% (pessimistic -11.60%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $106.79 (pessimistic $44.48, optimistic $160.90).
- **Fill PnL** (marked to mid): $-48.25 on 232 fills, $4,694 traded.
- **Net:** $58.54, pessimistic $-3.77. That is about $69 per day (pessimistic $-4).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 10 | 10 | 3.41 | -8.40 | -4.99 | -7.00 | -1.08 | 443 |
| 20261221/17 | 11 | 0 | 4.23 | -7.47 | -3.24 | -5.67 | +nan | 436 |
| 20261221/18 | 10 | 2 | 2.66 | 3.50 | 6.16 | 4.53 | +1.48 | 324 |
| 20261221/19 | 10 | 8 | 2.70 | -5.70 | -3.00 | -4.56 | -0.85 | 487 |
| 20261221/20 | 10 | 15 | 4.33 | 11.35 | 15.68 | 13.09 | -0.91 | 351 |
| 20261221/23 | 11 | 3 | 4.60 | 51.71 | 56.32 | 53.33 | +0.12 | 214 |
| 20261222/00 | 10 | 7 | 3.76 | -5.48 | -1.72 | -4.08 | +0.19 | 307 |
| 20261222/01 | 11 | 11 | 4.09 | -9.02 | -4.93 | -7.48 | -1.37 | 348 |
| 20261222/02 | 12 | 6 | 3.65 | 2.54 | 6.19 | 3.97 | -0.56 | 388 |
| 20261222/03 | 12 | 5 | 4.09 | 2.08 | 6.17 | 4.05 | +1.06 | 338 |
| 20261222/04 | 11 | 2 | 3.68 | -9.87 | -6.19 | -8.65 | -2.35 | 467 |
| 20261222/04 | 9 | 4 | 1.57 | 18.40 | 19.97 | 19.06 | +0.29 | 463 |
| 20261222/05 | 11 | 32 | 4.33 | -53.40 | -49.07 | -51.65 | -3.16 | 325 |
| 20261222/06 | 11 | 11 | 6.15 | 0.12 | 6.27 | 3.17 | +0.56 | 382 |
| 20261222/07 | 12 | 7 | 5.10 | 3.42 | 8.52 | 5.32 | -2.90 | 328 |
| 20261222/08 | 13 | 12 | 4.77 | -10.04 | -5.28 | -8.39 | -1.34 | 429 |
| 20261222/09 | 10 | 1 | 3.01 | -1.77 | 1.24 | -0.71 | +0.50 | 461 |
| 20261222/10 | 10 | 2 | 1.00 | -2.17 | -1.17 | -1.72 | -1.00 | 502 |
| 20261222/10 | 10 | 5 | 3.20 | -9.74 | -6.54 | -8.48 | -1.50 | 449 |
| 20261222/11 | 9 | 7 | 3.38 | -3.82 | -0.44 | -2.50 | -0.96 | 450 |
| 20261222/12 | 13 | 18 | 6.00 | -14.02 | -8.02 | -11.25 | -2.25 | 493 |
| 20261222/13 | 11 | 18 | 5.58 | -39.48 | -33.90 | -36.61 | +1.39 | 307 |
| 20261222/14 | 15 | 13 | 6.30 | 2.53 | 8.83 | 5.57 | -1.38 | 417 |
| 20261222/15 | 13 | 5 | 3.48 | -3.03 | 0.46 | -1.58 | -1.00 | 435 |
| 20261222/15 | 12 | 9 | 3.13 | -10.10 | -6.98 | -8.90 | -2.87 | 509 |
| 20261222/16 | 14 | 25 | 5.11 | 19.29 | 24.39 | 21.43 | +0.09 | 445 |
| 20261222/17 | 16 | 23 | 7.79 | 23.80 | 31.59 | 27.58 | -0.10 | 365 |
| 20261222/18 | 18 | 18 | 7.37 | -9.09 | -1.72 | -6.02 | -0.02 | 266 |
| 20261222/19 | 18 | 29 | 6.33 | -7.44 | -1.11 | -4.89 | -2.96 | 216 |
| 20261222/20 | 17 | 6 | 4.92 | 3.14 | 8.06 | 5.18 | +0.07 | 190 |
| 20261222/20 | 16 | 2 | 0.10 | -1.80 | -1.70 | -1.76 | -3.00 | 193 |
| 20261222/21 | 0 | 0 | 0.00 | -9.68 | -9.68 | -9.68 | +nan | 183 |
| 20261222/21 | 17 | 5 | 6.58 | 0.54 | 7.12 | 3.10 | +0.07 | 290 |
| 20261222/22 | 17 | 6 | 4.95 | 3.87 | 8.81 | 5.96 | -0.34 | 381 |
| 20261222/23 | 17 | 16 | 4.64 | 20.58 | 25.22 | 22.45 | -1.51 | 442 |
| 20261223/00 | 17 | 8 | 3.08 | -9.00 | -5.92 | -7.69 | +0.02 | 448 |
| 20261223/01 | 17 | 5 | 5.39 | -11.97 | -6.57 | -9.75 | -1.75 | 401 |
| 20261223/02 | 15 | 1 | 3.69 | -10.37 | -6.68 | -8.74 | +0.00 | 312 |
| 20261223/03 | 15 | 0 | 1.31 | 0.88 | 2.19 | 1.42 | +nan | 313 |
| 20261223/04 | 15 | 6 | 4.20 | -0.08 | 4.12 | 1.58 | -1.38 | 327 |
| 20261223/05 | 14 | 3 | 5.65 | -23.27 | -17.63 | -20.86 | -1.28 | 359 |
| 20261223/06 | 16 | 19 | 6.63 | 6.57 | 13.20 | 9.19 | -2.59 | 317 |
| 20261223/07 | 13 | 14 | 5.69 | 0.25 | 5.94 | 2.48 | -0.07 | 293 |
| 20261223/08 | 14 | 5 | 6.01 | -5.77 | 0.24 | -2.96 | -4.75 | 363 |
| 20261223/09 | 15 | 4 | 1.23 | -1.85 | -0.63 | -1.34 | -1.05 | 413 |
| 20261223/09 | 15 | 8 | 4.74 | -5.77 | -1.03 | -3.80 | -0.30 | 516 |
| 20261223/10 | 15 | 6 | 4.15 | -6.66 | -2.51 | -5.08 | -3.18 | 547 |
| 20261223/11 | 15 | 14 | 4.11 | -14.29 | -10.18 | -12.69 | -1.91 | 487 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.37 | -34.77 | -20.40 |
| Will SpaceX have between 100-119 launches in 2027? | 1.03 | -16.50 | -15.47 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.89 | -32.88 | -14.99 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.04 | -17.15 | -13.11 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 13.03 | -25.15 | -12.12 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.16 | -12.54 | -9.38 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.92 | -10.00 | -9.08 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.31 | 3.11 | 7.42 |
| Will Trump veto the chip export bill? | 12.91 | -4.32 | 8.59 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.79 | 3.91 | 8.71 |
| O/U 7.5 Rounds | 13.89 | -0.25 | 13.64 |
| US x Iran effective ceasefire continues through December 25, 2026? | 4.44 | 10.41 | 14.86 |
| Will 4 Jensen Huang affairs be reported by December 31? | 10.92 | 9.45 | 20.36 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 19.51 | 22.61 | 42.12 |