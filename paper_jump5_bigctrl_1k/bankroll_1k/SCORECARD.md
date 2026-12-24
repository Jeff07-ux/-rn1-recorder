# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 100 (86.3 h of data).
- **Reward:** $423.98 (pessimistic $182.42, optimistic $612.45).
- **Fill PnL** (marked to mid): $-542.89 on 803 fills, $16,499 traded.
- **Net:** $-118.91, pessimistic $-360.47. That is about $-33 per day (pessimistic $-100).
- **Hours with a positive net:** 48 of 100.

- **Open inventory now:** $344.36 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-148.11, pessimistic $-389.67. Inventory at liquidation $315.16 against $344.36 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -11.89% (pessimistic -36.05%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $93.43 (pessimistic $40.74, optimistic $129.22).
- **Fill PnL** (marked to mid): $-157.73 on 128 fills, $2,361 traded.
- **Net:** $-64.30, pessimistic $-116.99. That is about $-73 per day (pessimistic $-133).
- **Hours with a positive net:** 8 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261224/06 | 18 | 5 | 2.78 | -8.12 | -5.35 | -6.88 | -1.69 | 523 |
| 20261224/10 | 16 | 0 | 0.12 | -1.35 | -1.23 | -1.29 | +nan | 521 |
| 20261224/11 | 17 | 7 | 4.66 | -8.83 | -4.18 | -6.63 | -15.40 | 450 |
| 20261224/12 | 16 | 2 | 3.70 | -8.27 | -4.58 | -7.09 | +0.69 | 365 |
| 20261224/13 | 18 | 1 | 5.31 | -5.56 | -0.25 | -2.83 | -3.50 | 403 |
| 20261224/14 | 17 | 4 | 4.55 | 7.47 | 12.02 | 9.35 | -1.46 | 401 |
| 20261224/15 | 17 | 16 | 4.95 | -18.31 | -13.37 | -15.85 | -2.06 | 454 |
| 20261224/16 | 15 | 0 | 1.28 | -30.57 | -29.29 | -30.11 | +nan | 397 |
| 20261224/16 | 17 | 4 | 2.17 | -10.77 | -8.59 | -9.65 | -3.80 | 553 |
| 20261224/17 | 17 | 14 | 3.04 | -3.43 | -0.39 | -2.21 | +0.10 | 390 |
| 20261224/18 | 19 | 7 | 4.69 | -0.61 | 4.08 | 1.31 | +0.88 | 378 |
| 20261224/19 | 16 | 2 | 3.15 | -9.07 | -5.92 | -7.76 | -4.60 | 434 |
| 20261224/20 | 19 | 19 | 4.66 | -9.13 | -4.47 | -7.08 | -0.59 | 344 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 14.20 | -47.90 | -33.70 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.07 | -47.33 | -31.26 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.58 | -38.05 | -25.47 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.94 | -23.50 | -21.56 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.85 | -23.94 | -20.09 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.20 | -28.65 | -19.45 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 26.52 | -44.60 | -18.08 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.29 | -23.74 | -17.45 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 3.43 | 3.73 | 7.16 |
| O/U 5.5 Rounds | 8.38 | -1.08 | 7.30 |
| Will Paul win by KO/TKO/DQ? | 6.80 | 4.32 | 11.11 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 13.32 | -0.10 | 13.22 |
| O/U 7.5 Rounds | 28.41 | -5.23 | 23.18 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 24.34 | 13.60 | 37.94 |
| Will 4 Jensen Huang affairs be reported by December 31? | 14.98 | 43.82 | 58.80 |