# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 72 (62.2 h of data).
- **Reward:** $285.91 (pessimistic $120.81, optimistic $414.34).
- **Fill PnL** (marked to mid): $-274.65 on 630 fills, $12,586 traded.
- **Net:** $11.27, pessimistic $-153.84. That is about $4 per day (pessimistic $-59).
- **Hours with a positive net:** 34 of 72.

- **Open inventory now:** $314.47 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $0.71, pessimistic $-164.40. Inventory at liquidation $303.91 against $314.47 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +1.13% (pessimistic -15.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $98.45 (pessimistic $41.10, optimistic $145.57).
- **Fill PnL** (marked to mid): $-111.96 on 169 fills, $3,424 traded.
- **Net:** $-13.51, pessimistic $-70.85. That is about $-16 per day (pessimistic $-85).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261223/12 | 14 | 2 | 5.63 | 15.49 | 21.12 | 17.93 | -3.42 | 495 |
| 20261223/13 | 13 | 7 | 3.45 | -17.02 | -13.57 | -15.68 | -4.93 | 509 |
| 20261223/14 | 11 | 8 | 2.88 | -10.11 | -7.22 | -8.95 | -0.80 | 509 |
| 20261223/14 | 12 | 13 | 3.12 | -14.41 | -11.29 | -12.87 | -0.50 | 426 |
| 20261223/15 | 14 | 11 | 6.30 | -21.21 | -14.91 | -18.31 | -4.24 | 314 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.37 | -34.77 | -20.40 |
| Will Trump veto the chip export bill? | 14.94 | -34.38 | -19.44 |
| Will SpaceX have between 100-119 launches in 2027? | 1.03 | -16.50 | -15.47 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.89 | -32.88 | -14.99 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 13.03 | -25.15 | -12.12 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.14 | -17.15 | -12.02 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.16 | -12.54 | -9.38 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.37 | -0.86 | 6.51 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.31 | 3.11 | 7.42 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.79 | 3.91 | 8.71 |
| O/U 7.5 Rounds | 16.93 | -2.98 | 13.95 |
| US x Iran effective ceasefire continues through December 25, 2026? | 4.44 | 10.41 | 14.86 |
| Will 4 Jensen Huang affairs be reported by December 31? | 11.42 | 11.50 | 22.92 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 20.59 | 15.87 | 36.46 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |