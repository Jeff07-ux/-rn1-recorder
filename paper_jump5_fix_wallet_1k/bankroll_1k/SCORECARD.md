# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 95 (81.3 h of data).
- **Reward:** $405.03 (pessimistic $172.59, optimistic $574.44).
- **Fill PnL** (marked to mid): $-305.69 on 790 fills, $16,525 traded.
- **Net:** $99.33, pessimistic $-133.10. That is about $29 per day (pessimistic $-39).
- **Hours with a positive net:** 51 of 95.

- **Open inventory now:** $500.53 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $53.54, pessimistic $-178.89. Inventory at liquidation $454.74 against $500.53 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +9.93% (pessimistic -13.31%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 17 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.1 h of data).
- **Reward:** $83.07 (pessimistic $34.40, optimistic $115.73).
- **Fill PnL** (marked to mid): $-54.31 on 99 fills, $1,686 traded.
- **Net:** $28.76, pessimistic $-19.91. That is about $34 per day (pessimistic $-24).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -36.44 | -35.21 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.42 | -23.50 | -20.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.09 | -25.64 | -17.55 |
| Will SpaceX have between 100-119 launches in 2027? | 0.83 | -16.50 | -15.67 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.52 | -19.93 | -15.41 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 22.39 | -37.51 | -15.13 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.27 | -1.98 | 10.29 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.97 | 14.26 | 18.23 |
| O/U 7.5 Rounds | 24.69 | -1.99 | 22.71 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 39.28 | -14.63 | 24.65 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 28.27 | 5.35 | 33.62 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 25.58 | 11.11 | 36.69 |
| Will 4 Jensen Huang affairs be reported by December 31? | 12.30 | 48.79 | 61.09 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |