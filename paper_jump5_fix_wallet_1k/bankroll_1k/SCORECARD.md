# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 61 (52.1 h of data).
- **Reward:** $276.12 (pessimistic $118.13, optimistic $390.28).
- **Fill PnL** (marked to mid): $-151.57 on 630 fills, $13,905 traded.
- **Net:** $124.55, pessimistic $-33.44. That is about $57 per day (pessimistic $-15).
- **Hours with a positive net:** 31 of 61.

- **Open inventory now:** $292.77 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $117.10, pessimistic $-40.89. Inventory at liquidation $285.32 against $292.77 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +12.46% (pessimistic -3.34%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $118.88 (pessimistic $49.73, optimistic $167.54).
- **Fill PnL** (marked to mid): $-97.70 on 284 fills, $6,688 traded.
- **Net:** $21.18, pessimistic $-47.98. That is about $25 per day (pessimistic $-58).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/09 | 8 | 4 | 3.82 | 0.85 | 4.68 | 2.62 | +0.66 | 549 |
| 20261221/10 | 5 | 0 | 0.34 | -0.63 | -0.29 | -0.48 | +nan | 549 |
| 20261221/10 | 8 | 10 | 3.11 | -9.47 | -6.36 | -8.09 | -1.54 | 622 |
| 20261221/11 | 6 | 4 | 2.36 | 3.78 | 6.14 | 4.84 | +0.05 | 360 |
| 20261221/12 | 9 | 4 | 2.77 | -1.89 | 0.89 | -0.76 | -0.12 | 366 |
| 20261221/13 | 8 | 10 | 4.50 | 0.06 | 4.56 | 1.99 | -3.58 | 317 |
| 20261221/14 | 8 | 10 | 4.40 | -8.09 | -3.69 | -6.35 | -1.79 | 465 |
| 20261221/15 | 8 | 4 | 3.33 | -6.47 | -3.14 | -5.07 | -5.23 | 410 |
| 20261221/15 | 8 | 0 | 1.57 | -0.13 | 1.44 | 0.50 | +nan | 410 |
| 20261221/16 | 10 | 10 | 4.76 | -13.45 | -8.68 | -11.37 | -2.71 | 403 |
| 20261221/17 | 10 | 0 | 5.24 | -8.21 | -2.97 | -6.00 | +nan | 395 |
| 20261221/18 | 11 | 2 | 3.42 | 4.59 | 8.01 | 5.96 | +1.48 | 284 |
| 20261221/19 | 11 | 10 | 3.27 | -12.43 | -9.15 | -11.02 | -3.62 | 433 |
| 20261221/20 | 9 | 15 | 5.73 | 9.58 | 15.31 | 11.94 | -0.91 | 359 |
| 20261221/23 | 10 | 3 | 6.00 | 29.67 | 35.67 | 31.87 | +0.12 | 270 |
| 20261222/00 | 9 | 8 | 4.68 | -12.76 | -8.08 | -10.94 | -0.02 | 301 |
| 20261222/01 | 10 | 11 | 5.32 | 0.00 | 5.32 | 2.11 | -1.61 | 305 |
| 20261222/02 | 11 | 9 | 4.97 | 9.24 | 14.21 | 11.29 | -0.00 | 363 |
| 20261222/03 | 11 | 6 | 5.62 | -0.48 | 5.13 | 2.15 | +0.93 | 366 |
| 20261222/04 | 10 | 27 | 3.80 | -11.55 | -7.75 | -10.26 | -1.07 | 492 |
| 20261222/04 | 10 | 5 | 2.19 | 10.51 | 12.70 | 11.42 | +0.35 | 389 |
| 20261222/05 | 10 | 32 | 5.64 | -38.09 | -32.44 | -35.71 | -3.15 | 279 |
| 20261222/06 | 12 | 18 | 9.29 | 0.71 | 10.01 | 4.82 | +0.24 | 373 |
| 20261222/07 | 11 | 6 | 6.12 | -10.30 | -4.18 | -7.81 | -2.53 | 377 |
| 20261222/08 | 12 | 11 | 5.41 | -18.17 | -12.75 | -16.06 | -0.42 | 490 |
| 20261222/09 | 9 | 5 | 3.18 | 25.18 | 28.36 | 26.30 | -1.35 | 319 |
| 20261222/10 | 10 | 3 | 1.16 | -5.35 | -4.18 | -4.82 | -0.12 | 442 |
| 20261222/10 | 10 | 6 | 4.51 | -4.45 | 0.06 | -2.71 | -0.85 | 450 |
| 20261222/11 | 7 | 2 | 4.43 | 2.38 | 6.81 | 4.14 | -3.10 | 268 |
| 20261222/12 | 11 | 18 | 7.39 | -7.48 | -0.09 | -3.87 | -0.76 | 357 |
| 20261222/13 | 11 | 14 | 7.81 | -29.35 | -21.53 | -25.40 | -0.16 | 411 |
| 20261222/14 | 14 | 15 | 5.63 | 12.45 | 18.08 | 14.82 | +0.57 | 488 |
| 20261222/15 | 13 | 0 | 5.13 | -15.78 | -10.65 | -13.52 | +nan | 472 |
| 20261222/15 | 11 | 16 | 2.53 | -3.59 | -1.06 | -2.59 | -1.37 | 577 |
| 20261222/16 | 12 | 33 | 5.00 | 20.41 | 25.41 | 22.58 | -0.87 | 443 |
| 20261222/17 | 14 | 29 | 7.72 | -9.70 | -1.98 | -5.94 | -0.82 | 336 |
| 20261222/18 | 16 | 7 | 7.50 | -11.74 | -4.25 | -8.45 | -0.82 | 363 |
| 20261222/19 | 16 | 24 | 7.55 | 1.61 | 9.16 | 4.59 | -2.61 | 412 |
| 20261222/20 | 16 | 11 | 4.94 | 5.13 | 10.08 | 7.02 | +0.26 | 420 |
| 20261222/20 | 17 | 3 | 0.05 | -3.18 | -3.13 | -3.16 | -4.00 | 423 |
| 20261222/21 | 17 | 35 | 5.96 | -8.77 | -2.81 | -6.28 | -0.68 | 543 |
| 20261222/22 | 17 | 18 | 7.95 | -34.90 | -26.95 | -32.52 | -2.08 | 467 |
| 20261222/23 | 17 | 12 | 5.40 | -1.03 | 4.37 | 1.40 | -0.74 | 466 |
| 20261223/00 | 17 | 10 | 4.27 | 11.86 | 16.13 | 13.75 | +0.15 | 447 |
| 20261223/01 | 17 | 3 | 5.65 | -4.04 | 1.60 | -1.99 | +0.42 | 354 |
| 20261223/02 | 17 | 4 | 3.19 | -7.41 | -4.22 | -6.07 | -1.46 | 346 |
| 20261223/03 | 16 | 0 | 2.13 | -2.46 | -0.33 | -1.52 | +nan | 344 |
| 20261223/04 | 14 | 5 | 4.39 | -9.34 | -4.95 | -7.66 | +0.69 | 293 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -36.31 | -35.07 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.52 | -19.93 | -15.41 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 22.39 | -37.52 | -15.13 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 10.27 | -20.33 | -10.06 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.41 | -14.14 | -9.73 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.19 | -13.74 | -9.55 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 3.82 | -12.24 | -8.42 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.82 | 2.07 | 7.88 |
| Liu Guoliang purged by March 31, 2027? | 3.32 | 5.74 | 9.06 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 6.20 | 2.93 | 9.13 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.97 | 14.26 | 18.23 |
| Will 4 Jensen Huang affairs be reported by December 31? | 8.24 | 10.58 | 18.83 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 39.28 | -14.63 | 24.65 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 18.13 | 9.97 | 28.10 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |