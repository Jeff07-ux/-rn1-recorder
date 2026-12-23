# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 66 (57.1 h of data).
- **Reward:** $278.81 (pessimistic $118.97, optimistic $410.29).
- **Fill PnL** (marked to mid): $-321.99 on 609 fills, $13,078 traded.
- **Net:** $-43.18, pessimistic $-203.03. That is about $-18 per day (pessimistic $-85).
- **Hours with a positive net:** 35 of 66.

- **Open inventory now:** $476.92 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-65.13, pessimistic $-224.98. Inventory at liquidation $454.97 against $476.92 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -4.32% (pessimistic -20.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $109.28 (pessimistic $46.94, optimistic $166.26).
- **Fill PnL** (marked to mid): $-210.69 on 242 fills, $5,006 traded.
- **Net:** $-101.41, pessimistic $-163.76. That is about $-120 per day (pessimistic $-193).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 11 | 10 | 5.01 | -15.92 | -10.91 | -13.74 | -2.71 | 362 |
| 20261221/17 | 11 | 2 | 5.06 | -20.49 | -15.42 | -18.41 | -20.83 | 386 |
| 20261221/18 | 10 | 4 | 3.97 | 12.35 | 16.33 | 13.94 | +2.25 | 322 |
| 20261221/19 | 11 | 12 | 3.35 | 2.51 | 5.86 | 3.97 | -3.40 | 439 |
| 20261221/20 | 10 | 15 | 5.16 | 11.24 | 16.40 | 13.30 | -0.91 | 431 |
| 20261221/23 | 10 | 3 | 5.49 | 29.45 | 34.94 | 31.45 | +0.12 | 341 |
| 20261222/00 | 9 | 3 | 3.96 | -10.85 | -6.88 | -9.27 | -0.08 | 331 |
| 20261222/01 | 10 | 10 | 4.64 | -6.53 | -1.89 | -4.72 | -1.97 | 358 |
| 20261222/02 | 11 | 9 | 4.34 | 6.82 | 11.16 | 8.61 | -0.18 | 398 |
| 20261222/03 | 11 | 7 | 5.37 | 0.30 | 5.67 | 2.87 | +0.14 | 395 |
| 20261222/04 | 10 | 12 | 4.32 | 3.90 | 8.22 | 5.39 | -2.12 | 513 |
| 20261222/04 | 7 | 4 | 1.69 | 22.44 | 24.12 | 23.15 | +0.29 | 412 |
| 20261222/05 | 9 | 31 | 4.24 | -48.07 | -43.83 | -46.31 | -3.08 | 280 |
| 20261222/06 | 11 | 18 | 7.83 | -0.78 | 7.05 | 2.69 | +0.26 | 461 |
| 20261222/07 | 9 | 4 | 3.74 | -21.24 | -17.50 | -19.88 | -1.67 | 468 |
| 20261222/08 | 11 | 9 | 4.27 | -12.66 | -8.38 | -11.01 | -1.92 | 522 |
| 20261222/09 | 8 | 5 | 3.09 | 24.56 | 27.65 | 25.63 | -1.48 | 377 |
| 20261222/10 | 10 | 6 | 1.03 | -5.27 | -4.24 | -4.82 | -0.06 | 586 |
| 20261222/10 | 9 | 5 | 3.68 | -10.81 | -7.14 | -9.36 | -0.28 | 508 |
| 20261222/11 | 8 | 2 | 4.33 | 1.54 | 5.87 | 3.31 | -3.10 | 316 |
| 20261222/12 | 10 | 19 | 5.41 | -23.03 | -17.62 | -20.61 | -0.26 | 505 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.07 | -47.33 | -31.26 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.85 | -23.94 | -20.09 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 26.52 | -44.60 | -18.08 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.29 | -23.74 | -17.45 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 7.11 | -23.01 | -15.91 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.58 | -28.04 | -15.45 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.49 | -17.15 | -11.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.15 | -13.00 | -10.85 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.06 | 0.80 | 4.86 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 5.04 | -0.01 | 5.02 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.63 | 2.11 | 5.74 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 3.43 | 3.73 | 7.16 |
| O/U 7.5 Rounds | 15.51 | -0.25 | 15.27 |
| Will 4 Jensen Huang affairs be reported by December 31? | 10.02 | 5.95 | 15.97 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 17.23 | 14.05 | 31.27 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |