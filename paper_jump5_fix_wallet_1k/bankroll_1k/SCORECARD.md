# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 108 (92.4 h of data).
- **Reward:** $439.92 (pessimistic $186.99, optimistic $624.96).
- **Fill PnL** (marked to mid): $-339.22 on 875 fills, $18,244 traded.
- **Net:** $100.70, pessimistic $-152.23. That is about $26 per day (pessimistic $-40).
- **Hours with a positive net:** 59 of 108.

- **Open inventory now:** $438.91 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $91.79, pessimistic $-161.14. Inventory at liquidation $430.00 against $438.91 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +10.07% (pessimistic -15.22%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $58.89 (pessimistic $23.87, optimistic $84.21).
- **Fill PnL** (marked to mid): $-77.64 on 123 fills, $2,378 traded.
- **Net:** $-18.75, pessimistic $-53.77. That is about $-22 per day (pessimistic $-64).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/04 | 14 | 5 | 4.39 | -9.34 | -4.95 | -7.66 | +0.69 | 293 |
| 20261223/05 | 16 | 3 | 4.81 | -14.60 | -9.80 | -12.53 | -1.12 | 260 |
| 20261223/06 | 16 | 19 | 6.35 | -80.34 | -74.00 | -77.63 | -2.26 | 425 |
| 20261223/07 | 13 | 3 | 3.96 | 8.92 | 12.88 | 10.45 | +0.06 | 363 |
| 20261223/08 | 14 | 2 | 4.61 | 9.32 | 13.93 | 11.38 | -10.50 | 421 |
| 20261223/09 | 15 | 4 | 0.92 | -4.15 | -3.23 | -3.80 | -1.05 | 468 |
| 20261223/09 | 17 | 2 | 4.00 | 12.55 | 16.55 | 14.25 | +1.00 | 482 |
| 20261223/10 | 17 | 9 | 4.66 | -18.89 | -14.23 | -16.77 | -1.72 | 429 |
| 20261223/11 | 15 | 8 | 4.05 | -10.33 | -6.28 | -8.42 | +1.18 | 424 |
| 20261223/12 | 15 | 3 | 6.80 | 9.17 | 15.97 | 12.29 | -3.27 | 419 |
| 20261223/13 | 14 | 8 | 5.69 | -11.46 | -5.77 | -8.97 | -16.54 | 473 |
| 20261223/14 | 14 | 12 | 3.76 | -5.96 | -2.20 | -4.39 | +0.21 | 551 |
| 20261223/14 | 14 | 4 | 2.03 | 10.07 | 12.10 | 10.89 | -0.38 | 488 |
| 20261223/15 | 16 | 13 | 4.62 | -58.02 | -53.40 | -56.07 | -4.41 | 407 |
| 20261223/16 | 17 | 6 | 5.40 | 20.69 | 26.10 | 22.91 | -1.98 | 435 |
| 20261223/17 | 16 | 1 | 5.39 | 5.76 | 11.16 | 8.03 | -4.00 | 401 |
| 20261223/18 | 15 | 0 | 4.65 | -1.04 | 3.61 | 0.93 | +nan | 400 |
| 20261223/19 | 15 | 1 | 3.94 | -1.30 | 2.64 | 0.26 | -7.50 | 412 |
| 20261223/19 | 15 | 0 | 0.15 | 0.00 | 0.15 | 0.08 | +nan | 412 |
| 20261223/20 | 16 | 4 | 4.42 | 1.43 | 5.85 | 3.27 | -5.71 | 428 |
| 20261223/21 | 19 | 3 | 9.19 | -1.39 | 7.81 | 2.32 | -14.00 | 416 |
| 20261223/22 | 15 | 8 | 4.88 | 9.28 | 14.16 | 11.42 | -0.12 | 426 |
| 20261223/23 | 16 | 1 | 5.75 | 3.60 | 9.36 | 6.07 | -9.00 | 383 |
| 20261224/00 | 16 | 8 | 4.88 | 6.67 | 11.55 | 9.00 | -0.96 | 405 |
| 20261224/01 | 15 | 1 | 1.00 | -0.66 | 0.34 | -0.24 | +0.50 | 437 |
| 20261224/01 | 17 | 4 | 1.72 | -3.02 | -1.30 | -2.37 | -1.93 | 440 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -35.90 | -34.67 |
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
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 27.13 | 11.02 | 38.14 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 34.82 | 5.42 | 40.25 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 14.42 | 55.48 | 69.90 |