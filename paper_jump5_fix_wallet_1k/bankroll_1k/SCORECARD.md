# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 134 (115.3 h of data).
- **Reward:** $525.85 (pessimistic $223.08, optimistic $747.97).
- **Fill PnL** (marked to mid): $-388.64 on 1,061 fills, $21,873 traded.
- **Net:** $137.21, pessimistic $-165.56. That is about $29 per day (pessimistic $-34).
- **Hours with a positive net:** 75 of 134.

- **Open inventory now:** $429.92 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $124.76, pessimistic $-178.01. Inventory at liquidation $417.47 against $429.92 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +13.72% (pessimistic -16.56%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $80.37 (pessimistic $33.91, optimistic $114.61).
- **Fill PnL** (marked to mid): $-47.50 on 176 fills, $3,555 traded.
- **Net:** $32.86, pessimistic $-13.59. That is about $38 per day (pessimistic $-16).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/02 | 17 | 5 | 3.06 | -17.85 | -14.79 | -16.50 | -3.59 | 454 |
| 20261224/03 | 17 | 0 | 2.83 | -1.85 | 0.98 | -0.64 | +nan | 453 |
| 20261224/04 | 18 | 2 | 3.33 | -15.41 | -12.09 | -14.05 | -1.50 | 442 |
| 20261224/05 | 18 | 10 | 1.45 | -14.93 | -13.48 | -14.39 | -0.94 | 532 |
| 20261224/06 | 18 | 2 | 1.45 | 6.45 | 7.90 | 7.09 | +0.21 | 508 |
| 20261224/10 | 15 | 0 | 0.05 | 26.50 | 26.55 | 26.52 | +nan | 534 |
| 20261224/11 | 17 | 7 | 2.73 | -16.52 | -13.79 | -15.17 | -16.27 | 503 |
| 20261224/12 | 15 | 5 | 2.67 | -4.63 | -1.96 | -3.89 | -0.45 | 455 |
| 20261224/13 | 17 | 2 | 3.71 | -2.19 | 1.52 | -1.02 | -2.80 | 501 |
| 20261224/14 | 15 | 5 | 4.43 | 12.31 | 16.74 | 14.21 | -1.20 | 491 |
| 20261224/15 | 16 | 4 | 3.17 | -37.30 | -34.14 | -35.75 | -18.28 | 490 |
| 20261224/16 | 15 | 0 | 1.23 | -22.50 | -21.27 | -22.03 | +nan | 442 |
| 20261224/16 | 16 | 3 | 1.87 | -13.86 | -11.99 | -13.11 | -4.00 | 589 |
| 20261224/17 | 17 | 15 | 3.32 | 3.20 | 6.52 | 4.57 | -0.35 | 338 |
| 20261224/18 | 19 | 9 | 3.51 | 3.78 | 7.29 | 5.14 | +1.15 | 359 |
| 20261224/19 | 16 | 1 | 2.82 | 7.55 | 10.37 | 8.69 | -0.95 | 372 |
| 20261224/20 | 17 | 12 | 2.89 | -6.55 | -3.66 | -5.30 | +0.34 | 576 |
| 20261224/21 | 16 | 9 | 2.34 | 5.63 | 7.97 | 6.54 | +0.07 | 529 |
| 20261224/21 | 17 | 0 | 0.47 | -4.54 | -4.07 | -4.32 | +nan | 524 |
| 20261224/22 | 18 | 24 | 2.70 | -0.91 | 1.79 | 0.28 | +0.60 | 533 |
| 20261224/23 | 14 | 2 | 3.65 | -3.30 | 0.35 | -2.07 | -2.14 | 449 |
| 20261225/00 | 14 | 1 | 2.50 | 22.96 | 25.46 | 24.01 | -2.50 | 439 |
| 20261225/01 | 13 | 4 | 2.76 | 0.98 | 3.75 | 2.07 | -0.45 | 388 |
| 20261225/02 | 15 | 6 | 2.80 | -2.90 | -0.10 | -1.81 | -0.10 | 411 |
| 20261225/03 | 13 | 0 | 1.54 | -0.44 | 1.09 | 0.17 | +nan | 395 |
| 20261225/03 | 13 | 0 | 2.32 | -1.15 | 1.17 | -0.25 | +nan | 360 |
| 20261225/04 | 13 | 1 | 3.57 | -0.80 | 2.76 | 0.10 | +0.55 | 360 |
| 20261225/05 | 14 | 5 | 3.75 | -4.40 | -0.65 | -2.82 | -1.00 | 481 |
| 20261225/06 | 14 | 8 | 3.46 | -11.77 | -8.32 | -10.38 | -0.79 | 349 |
| 20261225/07 | 15 | 4 | 4.34 | 1.02 | 5.36 | 2.82 | -1.82 | 419 |
| 20261225/08 | 13 | 3 | 2.47 | 5.63 | 8.10 | 6.52 | +0.85 | 408 |
| 20261225/08 | 12 | 2 | 1.20 | 2.15 | 3.34 | 2.56 | +1.00 | 453 |
| 20261225/09 | 12 | 8 | 2.44 | -15.71 | -13.28 | -14.71 | -2.45 | 428 |
| 20261225/10 | 14 | 4 | 3.46 | -1.76 | 1.71 | -0.46 | -2.75 | 449 |
| 20261225/11 | 14 | 1 | 4.07 | 1.22 | 5.29 | 2.70 | -2.00 | 441 |
| 20261225/12 | 15 | 13 | 4.89 | 10.90 | 15.78 | 12.79 | -3.40 | 442 |
| 20261225/13 | 15 | 0 | 2.27 | 2.52 | 4.79 | 3.42 | +nan | 444 |
| 20261225/17 | 15 | 0 | 1.27 | -7.90 | -6.63 | -7.53 | +nan | 436 |
| 20261225/18 | 17 | 0 | 3.51 | -6.07 | -2.56 | -4.63 | +nan | 423 |
| 20261225/19 | 17 | 1 | 2.84 | -3.04 | -0.20 | -1.96 | -0.50 | 464 |
| 20261225/20 | 17 | 4 | 2.55 | 0.01 | 2.56 | 0.99 | -0.62 | 453 |
| 20261225/21 | 17 | 3 | 4.52 | -16.85 | -12.33 | -14.07 | -6.19 | 472 |
| 20261225/22 | 17 | 19 | 2.86 | 2.29 | 5.15 | 3.48 | -0.99 | 346 |
| 20261225/22 | 15 | 2 | 0.31 | 0.15 | 0.46 | 0.27 | -1.00 | 422 |
| 20261225/23 | 16 | 20 | 4.12 | -4.40 | -0.28 | -2.74 | -0.63 | 448 |
| 20261226/00 | 18 | 18 | 5.16 | 15.31 | 20.48 | 17.85 | -0.73 | 617 |
| 20261226/01 | 17 | 28 | 5.78 | -1.87 | 3.90 | 1.38 | -0.63 | 481 |
| 20261226/02 | 18 | 32 | 7.68 | -12.53 | -4.84 | -9.11 | -0.24 | 430 |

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
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.97 | 14.26 | 18.23 |
| Will Paul vs. Doumbe go the distance? | 7.65 | 13.76 | 21.41 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 39.28 | -14.63 | 24.65 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.85 | 15.49 | 47.35 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 46.96 | 1.41 | 48.38 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 16.97 | 50.38 | 67.34 |