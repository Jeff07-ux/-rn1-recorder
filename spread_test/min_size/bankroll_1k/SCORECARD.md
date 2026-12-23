# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_min_safe`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 60 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $113.77 (pessimistic $42.13, optimistic $178.48).
- **Fill PnL** (marked to mid): $-87.82 on 433 fills, $5,077 traded.
- **Net:** $25.95, pessimistic $-45.69. That is about $14 per day (pessimistic $-24).
- **Hours with a positive net:** 24 of 45.

- **Open inventory now:** $555.57 across 31 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-5.60, pessimistic $-77.24. Inventory at liquidation $524.02 against $555.57 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.59% (pessimistic -4.57%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 39 markets with about $1,470 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $76.95 (pessimistic $28.55, optimistic $118.61).
- **Fill PnL** (marked to mid): $-39.66 on 286 fills, $3,202 traded.
- **Net:** $37.29, pessimistic $-11.11. That is about $37 per day (pessimistic $-11).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 32 | 4 | 1.40 | -1.20 | 0.20 | -0.66 | -1.33 | 2 |
| 20261221/17 | 30 | 6 | 1.54 | -5.68 | -4.15 | -5.10 | -7.39 | 45 |
| 20261221/18 | 31 | 7 | 1.87 | -2.28 | -0.42 | -1.55 | -1.26 | 123 |
| 20261221/19 | 29 | 13 | 1.45 | 8.66 | 10.12 | 9.23 | -2.07 | 226 |
| 20261221/20 | 25 | 5 | 1.57 | -3.80 | -2.23 | -3.24 | -3.60 | 255 |
| 20261221/23 | 25 | 4 | 1.04 | -2.84 | -1.81 | -2.47 | -2.57 | 180 |
| 20261222/00 | 31 | 7 | 1.41 | -9.20 | -7.78 | -8.67 | -0.86 | 137 |
| 20261222/01 | 32 | 6 | 2.60 | -2.24 | 0.36 | -1.34 | -1.05 | 122 |
| 20261222/02 | 32 | 9 | 1.50 | -2.32 | -0.83 | -1.76 | -2.61 | 185 |
| 20261222/03 | 29 | 6 | 1.54 | 7.89 | 9.43 | 8.51 | -3.65 | 193 |
| 20261222/04 | 33 | 12 | 1.69 | -3.22 | -1.53 | -2.59 | -1.56 | 286 |
| 20261222/05 | 32 | 14 | 2.11 | 3.68 | 5.79 | 4.44 | -3.58 | 343 |
| 20261222/06 | 29 | 11 | 2.08 | -3.26 | -1.18 | -2.46 | -0.56 | 331 |
| 20261222/07 | 27 | 7 | 2.10 | 1.62 | 3.72 | 2.40 | -2.31 | 342 |
| 20261222/08 | 28 | 11 | 1.99 | -7.94 | -5.95 | -7.26 | -0.23 | 314 |
| 20261222/09 | 28 | 2 | 1.40 | 0.16 | 1.56 | 0.64 | -2.00 | 339 |
| 20261222/10 | 25 | 4 | 1.38 | -6.71 | -5.33 | -6.22 | -1.73 | 343 |
| 20261222/11 | 26 | 2 | 1.99 | 1.64 | 3.63 | 2.32 | -0.70 | 318 |
| 20261222/12 | 30 | 5 | 2.20 | -2.32 | -0.11 | -1.55 | -0.06 | 370 |
| 20261222/13 | 27 | 6 | 2.63 | -25.58 | -22.94 | -24.50 | -3.71 | 394 |
| 20261222/14 | 26 | 6 | 1.33 | 6.78 | 8.11 | 7.26 | -1.13 | 404 |
| 20261222/15 | 28 | 15 | 1.03 | -10.13 | -9.10 | -9.75 | -1.74 | 417 |
| 20261222/16 | 33 | 27 | 3.34 | -0.98 | 2.36 | 0.31 | -0.81 | 431 |
| 20261222/17 | 37 | 15 | 5.38 | 2.07 | 7.45 | 4.22 | -0.32 | 496 |
| 20261222/18 | 38 | 24 | 3.28 | -5.54 | -2.25 | -4.23 | -1.06 | 370 |
| 20261222/19 | 39 | 17 | 3.90 | -7.89 | -3.99 | -6.35 | -2.63 | 394 |
| 20261222/20 | 39 | 13 | 3.22 | 3.07 | 6.29 | 4.42 | -0.15 | 421 |
| 20261222/21 | 37 | 6 | 3.77 | 3.98 | 7.75 | 4.99 | +0.57 | 394 |
| 20261222/22 | 37 | 10 | 2.53 | -9.74 | -7.21 | -8.77 | -3.53 | 403 |
| 20261222/23 | 40 | 23 | 4.58 | -7.79 | -3.21 | -5.52 | -1.44 | 481 |
| 20261223/00 | 39 | 16 | 2.91 | -1.02 | 1.89 | 0.06 | -0.46 | 462 |
| 20261223/01 | 40 | 18 | 2.84 | -7.47 | -4.63 | -6.43 | -1.32 | 460 |
| 20261223/02 | 40 | 11 | 1.68 | 9.58 | 11.25 | 10.20 | +0.21 | 446 |
| 20261223/03 | 37 | 2 | 0.85 | 2.92 | 3.77 | 3.24 | -7.25 | 448 |
| 20261223/04 | 38 | 3 | 2.86 | 2.06 | 4.92 | 3.07 | -3.06 | 428 |
| 20261223/05 | 36 | 13 | 4.60 | -0.44 | 4.16 | 0.68 | -2.24 | 332 |
| 20261223/06 | 38 | 6 | 4.23 | -5.80 | -1.57 | -4.20 | -1.60 | 293 |
| 20261223/07 | 38 | 9 | 3.04 | -0.14 | 2.89 | 0.98 | -1.38 | 288 |
| 20261223/08 | 40 | 8 | 4.32 | 3.77 | 8.09 | 5.38 | -0.36 | 300 |
| 20261223/09 | 40 | 8 | 2.85 | -0.85 | 1.99 | 0.17 | -0.08 | 355 |
| 20261223/10 | 39 | 9 | 3.28 | 1.46 | 4.74 | 2.62 | -1.64 | 355 |
| 20261223/11 | 38 | 8 | 3.41 | -0.72 | 2.69 | 0.53 | -3.94 | 374 |
| 20261223/12 | 40 | 11 | 3.66 | 2.16 | 5.81 | 3.56 | -1.77 | 349 |
| 20261223/13 | 38 | 8 | 3.41 | -5.07 | -1.66 | -3.82 | -4.51 | 456 |
| 20261223/14 | 39 | 6 | 1.98 | -7.13 | -5.15 | -6.45 | -0.24 | 556 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 9.03 | -24.30 | -15.27 |
| Will Trump veto the chip export bill? | 5.23 | -10.85 | -5.62 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.42 | -4.20 | -3.78 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 0.70 | -4.18 | -3.47 |
| Will Sierra be acquired or acquihired before 2028? | 0.08 | -3.25 | -3.17 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 0.61 | -3.56 | -2.94 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 1.78 | -4.24 | -2.46 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.72 | -4.00 | -2.28 |
| O/U 4.5 Rounds | 2.64 | 0.20 | 2.84 |
| US x Iran effective ceasefire continues through December 31, 2026? | 1.27 | 1.88 | 3.15 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 2.95 | 0.86 | 3.81 |
| O/U 7.5 Rounds | 4.41 | -0.30 | 4.11 |
| Will 4 Jensen Huang affairs be reported by December 31? | 4.22 | 0.47 | 4.68 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 7.15 | -2.00 | 5.15 |
| US x Iran effective ceasefire continues through December 25, 2026? | 3.50 | 3.66 | 7.16 |
| Will Spider-Man die in Avengers: Doomsday? | 0.62 | 12.93 | 13.54 |