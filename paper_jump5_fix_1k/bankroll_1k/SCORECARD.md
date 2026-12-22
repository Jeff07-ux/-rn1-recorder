# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 58 (50.4 h of data).
- **Reward:** $245.06 (pessimistic $106.50, optimistic $344.39).
- **Fill PnL** (marked to mid): $-186.43 on 463 fills, $9,726 traded.
- **Net:** $58.63, pessimistic $-79.93. That is about $28 per day (pessimistic $-38).
- **Hours with a positive net:** 30 of 58.

- **Open inventory now:** $378.33 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $31.45, pessimistic $-107.11. Inventory at liquidation $351.15 against $378.33 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +5.86% (pessimistic -7.99%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $113.50 (pessimistic $47.67, optimistic $164.55).
- **Fill PnL** (marked to mid): $-45.27 on 263 fills, $6,148 traded.
- **Net:** $68.23, pessimistic $2.40. That is about $78 per day (pessimistic $3).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 8 | 9 | 6.53 | 22.05 | 28.58 | 24.54 | -0.30 | 153 |
| 20261221/01 | 11 | 8 | 8.71 | -2.61 | 6.09 | 1.22 | -0.50 | 202 |
| 20261221/02 | 9 | 3 | 3.26 | 1.35 | 4.60 | 2.63 | -1.32 | 221 |
| 20261221/03 | 10 | 2 | 3.50 | 4.91 | 8.41 | 6.51 | +1.50 | 202 |
| 20261221/04 | 9 | 4 | 3.42 | -4.20 | -0.78 | -2.55 | -6.00 | 198 |
| 20261221/04 | 10 | 3 | 1.73 | 0.69 | 2.42 | 1.45 | -0.49 | 255 |
| 20261221/05 | 9 | 8 | 5.53 | -11.45 | -5.92 | -8.88 | -3.13 | 206 |
| 20261221/06 | 9 | 19 | 4.34 | -32.98 | -28.64 | -30.94 | -5.62 | 435 |
| 20261221/07 | 8 | 8 | 2.42 | 0.36 | 2.77 | 1.52 | -3.41 | 406 |
| 20261221/08 | 9 | 14 | 4.70 | 0.78 | 5.48 | 3.18 | -3.21 | 525 |
| 20261221/09 | 8 | 4 | 4.53 | 1.06 | 5.59 | 3.21 | +0.66 | 501 |
| 20261221/10 | 5 | 0 | 0.34 | 2.82 | 3.16 | 2.98 | +nan | 504 |
| 20261221/10 | 7 | 8 | 2.87 | 4.93 | 7.80 | 6.24 | -1.28 | 457 |
| 20261221/11 | 7 | 0 | 2.16 | 1.80 | 3.96 | 2.79 | +nan | 336 |
| 20261221/12 | 8 | 1 | 2.38 | 1.04 | 3.42 | 2.04 | +0.50 | 265 |
| 20261221/13 | 8 | 3 | 3.37 | -5.03 | -1.66 | -3.59 | -3.00 | 389 |
| 20261221/14 | 8 | 10 | 3.39 | -15.31 | -11.92 | -14.02 | -1.51 | 581 |
| 20261221/15 | 7 | 3 | 2.38 | -3.70 | -1.32 | -2.76 | -10.53 | 525 |
| 20261221/15 | 7 | 0 | 1.38 | -1.38 | 0.00 | -0.82 | +nan | 524 |
| 20261221/16 | 9 | 15 | 3.56 | -10.15 | -6.59 | -8.70 | -2.47 | 465 |
| 20261221/17 | 10 | 0 | 4.57 | -6.90 | -2.33 | -4.97 | +nan | 458 |
| 20261221/18 | 10 | 2 | 3.11 | 3.92 | 7.02 | 5.19 | +1.48 | 346 |
| 20261221/19 | 10 | 8 | 3.72 | -5.02 | -1.30 | -3.37 | -0.85 | 509 |
| 20261221/20 | 10 | 17 | 4.58 | 9.09 | 13.66 | 10.92 | -0.47 | 415 |
| 20261221/23 | 10 | 3 | 5.91 | 36.27 | 42.18 | 38.52 | +0.12 | 296 |
| 20261222/00 | 10 | 7 | 4.10 | -6.24 | -2.13 | -4.69 | -0.02 | 361 |
| 20261222/01 | 11 | 11 | 4.79 | -7.75 | -2.96 | -5.89 | -1.61 | 418 |
| 20261222/02 | 11 | 9 | 4.56 | -0.24 | 4.32 | 1.65 | -0.00 | 509 |
| 20261222/03 | 10 | 7 | 5.59 | -4.68 | 0.90 | -2.07 | -0.68 | 534 |
| 20261222/04 | 9 | 8 | 4.01 | 17.23 | 21.24 | 18.58 | -1.84 | 581 |
| 20261222/04 | 10 | 5 | 2.05 | 15.90 | 17.96 | 16.75 | +0.35 | 559 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 4.10 | -23.92 | -19.82 |
| Anthropic announces its own chip before 2028? | 5.48 | -25.06 | -19.58 |
| Will Spider-Man die in Avengers: Doomsday? | 14.76 | -32.27 | -17.52 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 18.93 | -30.89 | -11.96 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.21 | -17.15 | -11.95 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.35 | -12.57 | -10.21 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 2.06 | -9.52 | -7.46 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between 0.1% and 0.3%? | 2.36 | -8.00 | -5.64 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.64 | 0.80 | 5.44 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 6.29 | -0.03 | 6.26 |
| Liu Guoliang purged by March 31, 2027? | 3.73 | 3.60 | 7.33 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.26 | 3.94 | 8.20 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.23 | 14.26 | 17.49 |
| Will 4 Jensen Huang affairs be reported by December 31? | 7.15 | 11.10 | 18.26 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 16.81 | 9.63 | 26.44 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 23.94 | 11.84 | 35.78 |