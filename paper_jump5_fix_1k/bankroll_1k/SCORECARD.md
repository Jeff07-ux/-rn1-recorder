# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 89 (76.4 h of data).
- **Reward:** $394.60 (pessimistic $173.03, optimistic $555.06).
- **Fill PnL** (marked to mid): $-367.34 on 681 fills, $14,862 traded.
- **Net:** $27.26, pessimistic $-194.31. That is about $9 per day (pessimistic $-61).
- **Hours with a positive net:** 46 of 89.

- **Open inventory now:** $349.67 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $15.74, pessimistic $-205.83. Inventory at liquidation $338.15 against $349.67 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.73% (pessimistic -19.43%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $124.85 (pessimistic $55.48, optimistic $173.83).
- **Fill PnL** (marked to mid): $-140.19 on 149 fills, $2,805 traded.
- **Net:** $-15.34, pessimistic $-84.71. That is about $-18 per day (pessimistic $-102).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/05 | 10 | 13 | 4.76 | -15.98 | -11.22 | -13.97 | -0.18 | 384 |
| 20261222/06 | 11 | 19 | 6.60 | -0.48 | 6.12 | 2.57 | -0.11 | 312 |
| 20261222/07 | 10 | 8 | 5.75 | -5.93 | -0.17 | -3.82 | -1.89 | 398 |
| 20261222/08 | 12 | 11 | 5.26 | -17.54 | -12.29 | -15.57 | -0.42 | 523 |
| 20261222/09 | 9 | 5 | 3.93 | 28.32 | 32.25 | 29.77 | -0.93 | 398 |
| 20261222/10 | 11 | 4 | 0.86 | -3.95 | -3.09 | -3.61 | -0.07 | 488 |
| 20261222/10 | 11 | 6 | 4.06 | -3.51 | 0.55 | -1.95 | -0.85 | 486 |
| 20261222/11 | 8 | 2 | 4.42 | 4.95 | 9.37 | 6.70 | -3.10 | 367 |
| 20261222/12 | 11 | 19 | 5.34 | -21.74 | -16.40 | -19.38 | -2.40 | 547 |
| 20261222/13 | 11 | 16 | 4.83 | -30.23 | -25.41 | -27.67 | +1.14 | 363 |
| 20261222/14 | 15 | 14 | 5.50 | -5.92 | -0.42 | -3.20 | -0.97 | 479 |
| 20261222/15 | 13 | 4 | 3.78 | -6.41 | -2.63 | -4.82 | -2.07 | 493 |
| 20261222/15 | 12 | 13 | 2.57 | -15.54 | -12.97 | -14.52 | -2.31 | 608 |
| 20261222/16 | 13 | 30 | 4.77 | 7.98 | 12.75 | 10.14 | -0.98 | 426 |
| 20261222/17 | 16 | 14 | 6.52 | 9.77 | 16.29 | 12.57 | +0.30 | 408 |
| 20261222/18 | 16 | 14 | 5.97 | -8.58 | -2.60 | -5.82 | -0.67 | 443 |
| 20261222/19 | 16 | 21 | 7.56 | -10.98 | -3.41 | -7.87 | -3.86 | 378 |
| 20261222/20 | 16 | 10 | 3.94 | 5.90 | 9.85 | 7.57 | +0.25 | 381 |
| 20261222/20 | 17 | 0 | 0.06 | -0.04 | 0.02 | -0.01 | +nan | 381 |
| 20261222/21 | 0 | 0 | 0.00 | -17.42 | -17.42 | -17.42 | +nan | 364 |
| 20261222/21 | 15 | 7 | 3.80 | -17.18 | -13.38 | -15.63 | -1.91 | 602 |
| 20261222/22 | 14 | 25 | 5.83 | -4.21 | 1.62 | -1.81 | -0.70 | 435 |
| 20261222/23 | 13 | 13 | 5.78 | -2.80 | 2.98 | 0.46 | -1.27 | 418 |
| 20261223/00 | 12 | 14 | 5.27 | -4.97 | 0.30 | -2.82 | +0.11 | 461 |
| 20261223/01 | 12 | 13 | 7.39 | -31.62 | -24.23 | -28.33 | -1.95 | 395 |
| 20261223/02 | 12 | 1 | 3.52 | -12.73 | -9.21 | -11.27 | +0.00 | 302 |
| 20261223/03 | 13 | 0 | 1.64 | 7.67 | 9.31 | 8.35 | +nan | 310 |
| 20261223/04 | 12 | 7 | 5.75 | 5.40 | 11.15 | 7.64 | -1.44 | 392 |
| 20261223/05 | 12 | 3 | 6.60 | -19.98 | -13.38 | -17.19 | -1.80 | 429 |
| 20261223/06 | 13 | 16 | 13.29 | -5.01 | 8.28 | 3.01 | -2.33 | 392 |
| 20261223/07 | 13 | 3 | 4.57 | -0.50 | 4.07 | 1.36 | +1.00 | 434 |
| 20261223/08 | 12 | 5 | 5.86 | 6.34 | 12.21 | 9.04 | +0.65 | 395 |
| 20261223/09 | 14 | 4 | 1.09 | -2.63 | -1.54 | -2.19 | -1.05 | 443 |
| 20261223/09 | 14 | 13 | 4.01 | 4.12 | 8.13 | 5.85 | -0.13 | 524 |
| 20261223/10 | 15 | 5 | 5.23 | -20.45 | -15.22 | -18.47 | -0.94 | 420 |
| 20261223/11 | 16 | 11 | 5.02 | -5.47 | -0.44 | -3.22 | +0.84 | 458 |
| 20261223/12 | 16 | 3 | 7.06 | 13.80 | 20.87 | 16.90 | -3.27 | 446 |
| 20261223/13 | 15 | 8 | 6.22 | -13.06 | -6.84 | -10.42 | -7.71 | 498 |
| 20261223/14 | 14 | 8 | 3.55 | -11.94 | -8.39 | -10.37 | -0.55 | 466 |
| 20261223/14 | 15 | 13 | 3.22 | -11.73 | -8.51 | -10.09 | -0.50 | 391 |
| 20261223/15 | 17 | 13 | 6.65 | -20.00 | -13.35 | -17.05 | -4.46 | 325 |
| 20261223/16 | 18 | 10 | 6.37 | -3.54 | 2.83 | -0.90 | -5.13 | 343 |
| 20261223/17 | 18 | 3 | 5.95 | 7.96 | 13.91 | 10.51 | -3.08 | 301 |
| 20261223/18 | 17 | 0 | 4.98 | 2.83 | 7.81 | 5.10 | +nan | 304 |
| 20261223/19 | 16 | 3 | 4.40 | -8.75 | -4.35 | -7.01 | -4.89 | 339 |
| 20261223/19 | 16 | 0 | 0.18 | 0.00 | 0.18 | 0.09 | +nan | 339 |
| 20261223/20 | 17 | 4 | 4.36 | -5.23 | -0.88 | -3.45 | -5.56 | 446 |
| 20261223/21 | 19 | 3 | 7.92 | -15.67 | -7.74 | -12.60 | -11.00 | 350 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Anthropic announces its own chip before 2028? | 6.45 | -26.94 | -20.49 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.45 | -28.28 | -19.83 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 4.10 | -23.92 | -19.82 |
| Will Trump veto the chip export bill? | 11.25 | -30.74 | -19.49 |
| Will Spider-Man die in Avengers: Doomsday? | 14.76 | -32.27 | -17.52 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 18.93 | -30.89 | -11.96 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 6.86 | -17.15 | -10.30 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.35 | -12.57 | -10.21 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 7.33 | 0.00 | 7.33 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 7.44 | 0.00 | 7.44 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 46.55 | -37.01 | 9.55 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 7.71 | 4.51 | 12.22 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.23 | 14.26 | 17.49 |
| O/U 7.5 Rounds | 20.63 | -1.24 | 19.39 |
| Will 4 Jensen Huang affairs be reported by December 31? | 11.52 | 12.14 | 23.66 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 21.56 | 10.80 | 32.36 |