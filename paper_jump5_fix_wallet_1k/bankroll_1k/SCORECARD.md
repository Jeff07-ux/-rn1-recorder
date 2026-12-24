# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 90 (77.4 h of data).
- **Reward:** $394.42 (pessimistic $168.66, optimistic $561.62).
- **Fill PnL** (marked to mid): $-315.30 on 774 fills, $16,233 traded.
- **Net:** $79.11, pessimistic $-146.64. That is about $25 per day (pessimistic $-45).
- **Hours with a positive net:** 48 of 90.

- **Open inventory now:** $531.75 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $20.88, pessimistic $-204.87. Inventory at liquidation $473.52 against $531.75 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.91% (pessimistic -14.66%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $97.65 (pessimistic $41.80, optimistic $138.61).
- **Fill PnL** (marked to mid): $-82.88 on 113 fills, $1,749 traded.
- **Net:** $14.77, pessimistic $-41.08. That is about $17 per day (pessimistic $-47).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -36.41 | -35.18 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| Will SpaceX have between 100-119 launches in 2027? | 0.83 | -16.50 | -15.67 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.52 | -19.93 | -15.41 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 22.39 | -37.51 | -15.13 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.90 | -15.00 | -12.10 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 7.00 | -17.73 | -10.72 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.27 | -1.98 | 10.29 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 3.97 | 14.26 | 18.23 |
| Will 4 Jensen Huang affairs be reported by December 31? | 12.07 | 8.01 | 20.08 |
| O/U 7.5 Rounds | 24.10 | 0.48 | 24.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 39.28 | -14.63 | 24.65 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 24.76 | 11.16 | 35.92 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 25.78 | 10.37 | 36.15 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |