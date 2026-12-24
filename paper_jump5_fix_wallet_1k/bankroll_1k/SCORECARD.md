# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 100 (85.4 h of data).
- **Reward:** $419.05 (pessimistic $178.63, optimistic $594.81).
- **Fill PnL** (marked to mid): $-363.84 on 817 fills, $17,168 traded.
- **Net:** $55.20, pessimistic $-185.21. That is about $16 per day (pessimistic $-52).
- **Hours with a positive net:** 53 of 100.

- **Open inventory now:** $338.29 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $49.44, pessimistic $-190.97. Inventory at liquidation $332.53 against $338.29 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +5.52% (pessimistic -18.52%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 17 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.1 h of data).
- **Reward:** $75.87 (pessimistic $31.60, optimistic $106.06).
- **Fill PnL** (marked to mid): $-85.00 on 90 fills, $1,756 traded.
- **Net:** $-9.13, pessimistic $-53.40. That is about $-11 per day (pessimistic $-64).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/20 | 17 | 3 | 0.05 | -3.18 | -3.13 | -3.16 | -4.00 | 423 |
| 20261222/21 | 17 | 35 | 5.96 | -8.77 | -2.81 | -6.28 | -0.68 | 543 |
| 20261222/22 | 17 | 18 | 7.95 | -34.90 | -26.95 | -32.52 | -2.08 | 467 |
| 20261222/23 | 17 | 12 | 5.40 | -1.03 | 4.37 | 1.40 | -0.74 | 466 |
| 20261223/00 | 17 | 10 | 4.27 | 11.86 | 16.13 | 13.75 | +0.15 | 447 |
| 20261223/01 | 17 | 3 | 5.65 | -4.04 | 1.60 | -1.99 | +0.42 | 354 |
| 20261223/02 | 17 | 4 | 3.19 | -7.41 | -4.22 | -6.07 | -1.46 | 346 |
| 20261223/03 | 16 | 0 | 2.13 | -2.46 | -0.33 | -1.52 | +nan | 344 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -35.93 | -34.70 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.93 | -28.28 | -24.35 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.42 | -23.50 | -20.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.09 | -25.64 | -17.55 |
| Will SpaceX have between 100-119 launches in 2027? | 0.83 | -16.50 | -15.67 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.52 | -19.93 | -15.41 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.27 | -1.98 | 10.29 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.97 | 14.26 | 18.23 |
| O/U 7.5 Rounds | 26.74 | -3.36 | 23.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 39.28 | -14.63 | 24.65 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 26.14 | 10.96 | 37.09 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 31.52 | 6.23 | 37.75 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 13.16 | 56.96 | 70.12 |