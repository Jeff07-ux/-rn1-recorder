# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 217 (186.6 h of data).
- **Reward:** $868.64 (pessimistic $358.44, optimistic $1,231.75).
- **Fill PnL** (marked to mid): $-451.86 on 2,134 fills, $40,908 traded.
- **Net:** $416.78, pessimistic $-93.42. That is about $54 per day (pessimistic $-12).
- **Hours with a positive net:** 133 of 217.

- **Open inventory now:** $293.51 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $409.60, pessimistic $-100.60. Inventory at liquidation $286.33 against $293.51 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +41.68% (pessimistic -9.34%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $130.49 (pessimistic $51.90, optimistic $185.67).
- **Fill PnL** (marked to mid): $-62.52 on 185 fills, $3,501 traded.
- **Net:** $67.97, pessimistic $-10.62. That is about $80 per day (pessimistic $-13).
- **Hours with a positive net:** 20 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261228/18 | 26 | 10 | 10.30 | -1.29 | 9.01 | 3.46 | -1.26 | 567 |
| 20261228/19 | 25 | 1 | 1.19 | 1.41 | 2.60 | 1.86 | -2.50 | 611 |
| 20261228/19 | 23 | 9 | 8.14 | 1.61 | 9.75 | 5.34 | -1.39 | 518 |
| 20261228/20 | 21 | 3 | 5.86 | -2.67 | 3.18 | -0.30 | +0.49 | 464 |
| 20261228/21 | 24 | 9 | 5.94 | -4.54 | 1.40 | -2.12 | -1.84 | 356 |
| 20261228/22 | 19 | 5 | 7.16 | -2.84 | 4.32 | 0.25 | -0.38 | 303 |
| 20261228/23 | 19 | 5 | 6.11 | -0.20 | 5.91 | 2.29 | -3.50 | 314 |
| 20261229/00 | 20 | 8 | 4.73 | -2.03 | 2.70 | -0.24 | +0.54 | 477 |
| 20261229/00 | 20 | 1 | 1.21 | 1.71 | 2.92 | 2.15 | -0.00 | 469 |
| 20261229/01 | 19 | 7 | 2.14 | -14.88 | -12.74 | -14.19 | -2.98 | 440 |
| 20261229/02 | 18 | 8 | 3.93 | 2.66 | 6.59 | 4.14 | +1.07 | 306 |
| 20261229/03 | 18 | 1 | 3.21 | 2.79 | 6.00 | 4.04 | +1.50 | 373 |
| 20261229/04 | 19 | 24 | 23.43 | -3.41 | 20.02 | 6.46 | -0.39 | 496 |
| 20261229/05 | 18 | 6 | 12.02 | -10.84 | 1.18 | -6.44 | +0.40 | 517 |
| 20261229/05 | 19 | 0 | 0.41 | 0.09 | 0.50 | 0.26 | +nan | 517 |
| 20261229/06 | 18 | 2 | 5.82 | -3.89 | 1.93 | -2.16 | +0.35 | 511 |
| 20261229/07 | 19 | 33 | 8.81 | 4.76 | 13.57 | 7.81 | -0.35 | 299 |
| 20261229/08 | 21 | 0 | 5.97 | -5.49 | 0.49 | -3.33 | +nan | 294 |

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
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 15.16 | 11.79 | 26.95 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 15.19 | 12.61 | 27.80 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 13.26 | 34.07 | 47.34 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 35.00 | 13.36 | 48.36 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.53 | 36.83 | 56.36 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.75 | 57.09 | 78.84 |