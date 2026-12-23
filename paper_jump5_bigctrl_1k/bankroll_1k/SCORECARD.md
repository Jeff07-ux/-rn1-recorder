# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 78 (67.2 h of data).
- **Reward:** $341.55 (pessimistic $146.40, optimistic $498.75).
- **Fill PnL** (marked to mid): $-401.78 on 683 fills, $14,353 traded.
- **Net:** $-60.23, pessimistic $-255.38. That is about $-22 per day (pessimistic $-91).
- **Hours with a positive net:** 41 of 78.

- **Open inventory now:** $355.83 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-74.29, pessimistic $-269.44. Inventory at liquidation $341.77 against $355.83 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -6.02% (pessimistic -25.54%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $120.02 (pessimistic $51.65, optimistic $173.14).
- **Fill PnL** (marked to mid): $-210.37 on 181 fills, $3,329 traded.
- **Net:** $-90.35, pessimistic $-158.72. That is about $-109 per day (pessimistic $-191).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 14.20 | -47.90 | -33.71 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.07 | -47.33 | -31.26 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.58 | -38.05 | -25.46 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.85 | -23.94 | -20.09 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 26.52 | -44.60 | -18.08 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.29 | -23.74 | -17.45 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 7.11 | -23.01 | -15.91 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.15 | -13.00 | -10.85 |
| Will Paul win by KO/TKO/DQ? | 5.39 | 0.69 | 6.08 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 3.43 | 3.73 | 7.16 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 8.00 | 0.00 | 8.00 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 19.13 | -3.88 | 15.24 |
| O/U 7.5 Rounds | 22.37 | -1.24 | 21.13 |
| Will 4 Jensen Huang affairs be reported by December 31? | 11.39 | 13.33 | 24.72 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 20.20 | 11.35 | 31.55 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |