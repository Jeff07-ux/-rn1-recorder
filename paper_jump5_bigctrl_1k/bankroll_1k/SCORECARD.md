# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 87 (75.3 h of data).
- **Reward:** $378.92 (pessimistic $162.57, optimistic $553.94).
- **Fill PnL** (marked to mid): $-436.32 on 722 fills, $14,991 traded.
- **Net:** $-57.39, pessimistic $-273.75. That is about $-18 per day (pessimistic $-87).
- **Hours with a positive net:** 46 of 87.

- **Open inventory now:** $517.77 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-116.44, pessimistic $-332.80. Inventory at liquidation $458.72 against $517.77 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -5.74% (pessimistic -27.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $114.91 (pessimistic $50.05, optimistic $165.10).
- **Fill PnL** (marked to mid): $-124.37 on 143 fills, $2,391 traded.
- **Net:** $-9.45, pessimistic $-74.32. That is about $-11 per day (pessimistic $-85).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/13 | 10 | 15 | 3.72 | -33.46 | -29.73 | -31.59 | +1.26 | 311 |
| 20261222/14 | 14 | 13 | 5.65 | 3.22 | 8.87 | 5.98 | -1.36 | 423 |
| 20261222/15 | 12 | 0 | 3.49 | 6.56 | 10.05 | 8.04 | +nan | 429 |
| 20261222/15 | 11 | 16 | 2.42 | -14.39 | -11.97 | -13.40 | -1.70 | 568 |
| 20261222/16 | 13 | 32 | 4.39 | 5.03 | 9.42 | 7.01 | -1.25 | 293 |
| 20261222/17 | 17 | 10 | 8.13 | 4.37 | 12.50 | 8.59 | -0.04 | 285 |
| 20261222/18 | 18 | 11 | 6.89 | -10.87 | -3.98 | -7.84 | -1.92 | 303 |
| 20261222/19 | 16 | 24 | 8.05 | -23.21 | -15.16 | -19.91 | -2.79 | 333 |
| 20261222/20 | 15 | 7 | 5.29 | 1.94 | 7.23 | 4.15 | +0.56 | 293 |
| 20261222/20 | 18 | 0 | 0.08 | -0.47 | -0.39 | -0.44 | +nan | 293 |
| 20261222/21 | 0 | 0 | 0.00 | -17.42 | -17.42 | -17.42 | +nan | 275 |
| 20261222/21 | 15 | 5 | 3.73 | -32.17 | -28.44 | -30.75 | -3.20 | 500 |
| 20261222/22 | 15 | 12 | 5.25 | -7.42 | -2.17 | -5.32 | -0.51 | 403 |
| 20261222/23 | 14 | 13 | 4.35 | 15.05 | 19.40 | 16.98 | -3.11 | 433 |
| 20261223/00 | 14 | 5 | 3.42 | -0.54 | 2.88 | 0.96 | +0.69 | 553 |
| 20261223/01 | 13 | 12 | 5.60 | -12.93 | -7.33 | -10.72 | -0.97 | 388 |
| 20261223/02 | 15 | 17 | 4.12 | -14.72 | -10.60 | -12.98 | -1.45 | 388 |
| 20261223/03 | 17 | 0 | 1.29 | 8.62 | 9.90 | 9.15 | +nan | 397 |
| 20261223/04 | 16 | 8 | 4.74 | 5.30 | 10.04 | 7.30 | -1.80 | 321 |
| 20261223/05 | 13 | 2 | 6.16 | -27.37 | -21.22 | -24.81 | -1.80 | 350 |
| 20261223/06 | 14 | 23 | 7.77 | -108.12 | -100.35 | -104.86 | -3.31 | 401 |
| 20261223/07 | 12 | 9 | 5.54 | 10.46 | 16.00 | 12.64 | +0.54 | 358 |
| 20261223/08 | 12 | 2 | 6.04 | 21.53 | 27.57 | 24.31 | +0.50 | 360 |
| 20261223/09 | 13 | 4 | 1.22 | -3.30 | -2.08 | -2.79 | -1.05 | 408 |
| 20261223/09 | 14 | 14 | 4.78 | 15.66 | 20.44 | 17.73 | -0.12 | 477 |
| 20261223/10 | 16 | 10 | 5.03 | -13.13 | -8.11 | -11.04 | -1.53 | 452 |
| 20261223/11 | 15 | 6 | 5.00 | -12.57 | -7.57 | -10.29 | -1.58 | 477 |
| 20261223/12 | 15 | 3 | 7.13 | 20.79 | 27.92 | 23.94 | -3.27 | 485 |
| 20261223/13 | 14 | 7 | 5.05 | -19.86 | -14.82 | -17.75 | -4.93 | 497 |
| 20261223/14 | 13 | 8 | 3.70 | -12.91 | -9.21 | -11.33 | -0.80 | 494 |
| 20261223/14 | 14 | 13 | 2.85 | -24.91 | -22.06 | -23.61 | -0.50 | 400 |
| 20261223/15 | 15 | 16 | 7.05 | -31.20 | -24.15 | -27.94 | -3.27 | 282 |
| 20261223/16 | 18 | 11 | 7.35 | 1.50 | 8.85 | 4.61 | -5.24 | 306 |
| 20261223/17 | 17 | 5 | 7.56 | 7.79 | 15.35 | 11.11 | -2.43 | 272 |
| 20261223/18 | 18 | 0 | 5.26 | 2.49 | 7.75 | 4.81 | +nan | 275 |
| 20261223/19 | 17 | 3 | 5.60 | -6.85 | -1.26 | -4.39 | -4.89 | 312 |
| 20261223/19 | 15 | 0 | 0.19 | 0.00 | 0.19 | 0.09 | +nan | 312 |
| 20261223/20 | 16 | 4 | 4.44 | -2.85 | 1.59 | -0.91 | -5.56 | 364 |
| 20261223/21 | 20 | 4 | 6.55 | -13.77 | -7.22 | -10.99 | -4.75 | 356 |
| 20261223/22 | 17 | 9 | 5.65 | 10.93 | 16.59 | 13.27 | +0.20 | 261 |
| 20261223/23 | 16 | 0 | 6.28 | 0.77 | 7.06 | 3.58 | +nan | 261 |
| 20261224/00 | 16 | 7 | 5.56 | 3.22 | 8.77 | 5.87 | -1.24 | 283 |
| 20261224/01 | 16 | 1 | 1.86 | -0.05 | 1.80 | 0.82 | +0.50 | 315 |
| 20261224/01 | 16 | 4 | 3.14 | -4.67 | -1.53 | -3.35 | -1.93 | 414 |
| 20261224/02 | 16 | 5 | 4.72 | -13.14 | -8.42 | -11.06 | -3.59 | 429 |
| 20261224/03 | 16 | 1 | 3.86 | -3.30 | 0.56 | -1.75 | +0.50 | 429 |
| 20261224/04 | 18 | 5 | 4.17 | -12.73 | -8.57 | -11.05 | +1.17 | 447 |
| 20261224/05 | 18 | 7 | 2.14 | -15.56 | -13.42 | -14.70 | -0.37 | 518 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 14.20 | -47.90 | -33.70 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.07 | -47.33 | -31.26 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.58 | -38.05 | -25.47 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.85 | -23.94 | -20.09 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 26.52 | -44.60 | -18.08 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.29 | -23.74 | -17.45 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 7.11 | -23.01 | -15.91 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.42 | -15.00 | -13.58 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 3.43 | 3.73 | 7.16 |
| Will Jake Paul win by decision? | 6.92 | 0.41 | 7.33 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 13.20 | 0.03 | 13.24 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 25.04 | -8.98 | 16.07 |
| Will 4 Jensen Huang affairs be reported by December 31? | 12.75 | 4.66 | 17.41 |
| O/U 7.5 Rounds | 24.34 | 0.48 | 24.82 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 22.11 | 13.07 | 35.18 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |