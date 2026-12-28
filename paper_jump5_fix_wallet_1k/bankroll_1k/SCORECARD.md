# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 199 (171.4 h of data).
- **Reward:** $752.26 (pessimistic $312.10, optimistic $1,065.66).
- **Fill PnL** (marked to mid): $-414.81 on 2,002 fills, $38,384 traded.
- **Net:** $337.46, pessimistic $-102.71. That is about $47 per day (pessimistic $-14).
- **Hours with a positive net:** 116 of 199.

- **Open inventory now:** $549.96 across 24 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $310.55, pessimistic $-129.62. Inventory at liquidation $523.05 against $549.96 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +33.75% (pessimistic -10.27%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 24 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $103.42 (pessimistic $41.01, optimistic $141.89).
- **Fill PnL** (marked to mid): $-0.89 on 479 fills, $8,240 traded.
- **Net:** $102.53, pessimistic $40.12. That is about $118 per day (pessimistic $46).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/17 | 23 | 19 | 4.41 | 7.58 | 12.00 | 9.48 | -0.62 | 399 |
| 20261226/18 | 24 | 6 | 1.98 | -13.90 | -11.91 | -13.18 | -1.33 | 411 |
| 20261226/19 | 23 | 18 | 2.30 | 7.13 | 9.43 | 8.07 | +0.15 | 499 |
| 20261226/20 | 22 | 2 | 1.16 | -1.32 | -0.16 | -0.84 | +0.23 | 533 |
| 20261226/23 | 23 | 18 | 1.51 | -7.63 | -6.12 | -7.10 | -0.20 | 552 |
| 20261227/00 | 24 | 11 | 2.46 | -10.89 | -8.43 | -10.11 | -0.57 | 277 |
| 20261227/01 | 24 | 1 | 2.60 | 6.40 | 9.00 | 7.07 | +0.50 | 289 |
| 20261227/02 | 26 | 8 | 2.56 | 4.66 | 7.22 | 5.79 | -1.48 | 257 |
| 20261227/03 | 24 | 4 | 3.18 | 0.19 | 3.37 | 1.17 | -0.77 | 279 |
| 20261227/04 | 25 | 3 | 1.39 | -3.36 | -1.97 | -2.85 | -5.12 | 248 |
| 20261227/04 | 25 | 1 | 0.86 | 0.27 | 1.13 | 0.60 | +0.50 | 244 |
| 20261227/05 | 23 | 5 | 1.81 | -2.35 | -0.54 | -1.68 | -0.91 | 244 |
| 20261227/06 | 26 | 7 | 2.72 | -4.23 | -1.50 | -3.36 | -0.05 | 319 |
| 20261227/07 | 26 | 5 | 3.54 | 0.75 | 4.29 | 2.23 | +0.15 | 407 |
| 20261227/08 | 25 | 6 | 3.69 | -10.07 | -6.38 | -8.60 | -2.13 | 366 |
| 20261227/09 | 25 | 5 | 3.71 | 8.68 | 12.39 | 10.21 | +0.14 | 367 |
| 20261227/09 | 24 | 0 | 0.13 | -0.03 | 0.11 | 0.03 | +nan | 367 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 367 |
| 20261227/10 | 24 | 20 | 3.86 | -14.88 | -11.02 | -13.16 | +0.04 | 440 |
| 20261227/11 | 23 | 22 | 3.69 | 10.01 | 13.70 | 11.49 | -1.36 | 414 |
| 20261227/12 | 23 | 21 | 4.60 | 10.44 | 15.05 | 12.22 | +0.62 | 403 |
| 20261227/13 | 25 | 25 | 5.19 | 11.05 | 16.23 | 12.75 | +0.87 | 485 |
| 20261227/14 | 25 | 25 | 5.49 | 0.07 | 5.56 | 2.14 | +0.93 | 588 |
| 20261227/15 | 23 | 17 | 5.12 | -4.63 | 0.49 | -2.41 | +1.39 | 427 |
| 20261227/15 | 24 | 19 | 3.12 | -24.04 | -20.92 | -22.71 | -0.65 | 502 |
| 20261227/16 | 24 | 65 | 9.56 | 20.07 | 29.63 | 25.05 | -0.25 | 361 |
| 20261227/17 | 26 | 30 | 9.86 | 18.82 | 28.69 | 22.96 | -0.84 | 347 |
| 20261227/18 | 25 | 43 | 7.09 | -1.02 | 6.06 | 2.17 | +0.51 | 322 |
| 20261227/19 | 25 | 25 | 2.78 | -3.21 | -0.42 | -2.12 | -1.39 | 322 |
| 20261227/20 | 26 | 13 | 3.14 | 3.40 | 6.55 | 4.58 | -0.99 | 374 |
| 20261227/20 | 24 | 2 | 0.72 | 5.10 | 5.82 | 5.39 | +0.79 | 340 |
| 20261227/21 | 27 | 6 | 2.37 | -1.05 | 1.32 | -0.16 | -0.22 | 291 |
| 20261227/22 | 28 | 11 | 3.80 | -6.29 | -2.48 | -5.08 | -1.77 | 372 |
| 20261227/23 | 25 | 10 | 3.25 | 5.07 | 8.32 | 6.24 | -1.80 | 409 |
| 20261228/00 | 23 | 41 | 2.90 | -0.71 | 2.20 | 0.37 | -0.59 | 249 |
| 20261228/01 | 22 | 12 | 5.64 | 9.48 | 15.12 | 11.64 | +1.18 | 260 |
| 20261228/02 | 21 | 7 | 0.87 | 0.52 | 1.39 | 0.83 | -0.66 | 343 |
| 20261228/08 | 18 | 51 | 8.60 | -18.84 | -10.24 | -15.81 | -0.98 | 459 |
| 20261228/09 | 19 | 12 | 4.99 | -13.78 | -8.79 | -12.18 | +0.17 | 379 |
| 20261228/10 | 21 | 22 | 6.04 | 16.40 | 22.44 | 18.56 | +0.23 | 521 |
| 20261228/11 | 22 | 27 | 5.00 | -7.19 | -2.19 | -5.42 | -0.01 | 451 |
| 20261228/12 | 22 | 30 | 9.57 | 21.83 | 31.40 | 25.71 | +0.07 | 546 |
| 20261228/13 | 22 | 12 | 2.55 | -0.60 | 1.95 | 0.28 | -0.83 | 424 |
| 20261228/13 | 23 | 1 | 0.25 | 1.24 | 1.48 | 1.33 | +0.50 | 505 |
| 20261228/14 | 24 | 5 | 1.19 | -6.76 | -5.57 | -6.30 | -0.42 | 464 |
| 20261228/15 | 25 | 4 | 1.98 | 5.20 | 7.17 | 5.93 | +0.80 | 382 |
| 20261228/16 | 25 | 10 | 2.46 | -14.70 | -12.24 | -13.64 | -5.39 | 549 |
| 20261228/17 | 24 | 21 | 5.70 | -9.84 | -4.14 | -7.49 | -2.29 | 550 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -35.88 | -34.65 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.93 | -28.28 | -24.35 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.42 | -23.50 | -20.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.09 | -25.64 | -17.55 |
| Will SpaceX have between 100-119 launches in 2027? | 0.83 | -16.50 | -15.67 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.52 | -19.93 | -15.41 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 12.94 | 11.70 | 24.63 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 39.28 | -14.63 | 24.65 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 13.26 | 34.07 | 47.34 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 34.05 | 14.16 | 48.21 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.53 | 36.83 | 56.36 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.75 | 55.34 | 76.09 |