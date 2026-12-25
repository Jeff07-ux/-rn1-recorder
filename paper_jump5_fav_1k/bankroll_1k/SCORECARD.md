# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 105 (90.4 h of data).
- **Reward:** $387.27 (pessimistic $162.71, optimistic $558.60).
- **Fill PnL** (marked to mid): $-430.91 on 777 fills, $15,268 traded.
- **Net:** $-43.64, pessimistic $-268.21. That is about $-12 per day (pessimistic $-71).
- **Hours with a positive net:** 51 of 105.

- **Open inventory now:** $424.66 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-38.95, pessimistic $-263.52. Inventory at liquidation $429.35 against $424.66 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -4.36% (pessimistic -26.82%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $57.52 (pessimistic $23.74, optimistic $84.91).
- **Fill PnL** (marked to mid): $-159.10 on 112 fills, $2,041 traded.
- **Net:** $-101.58, pessimistic $-135.36. That is about $-121 per day (pessimistic $-161).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/03 | 15 | 0 | 1.31 | 0.88 | 2.19 | 1.42 | +nan | 313 |
| 20261223/04 | 15 | 6 | 4.20 | -0.08 | 4.12 | 1.58 | -1.38 | 327 |
| 20261223/05 | 14 | 3 | 5.65 | -23.27 | -17.63 | -20.86 | -1.28 | 359 |
| 20261223/06 | 16 | 19 | 6.63 | 6.57 | 13.20 | 9.19 | -2.59 | 317 |
| 20261223/07 | 13 | 14 | 5.69 | 0.25 | 5.94 | 2.48 | -0.07 | 293 |
| 20261223/08 | 14 | 5 | 6.01 | -5.77 | 0.24 | -2.96 | -4.75 | 363 |
| 20261223/09 | 15 | 4 | 1.23 | -1.85 | -0.63 | -1.34 | -1.05 | 413 |
| 20261223/09 | 15 | 8 | 4.74 | -5.77 | -1.03 | -3.80 | -0.30 | 516 |
| 20261223/10 | 15 | 6 | 4.15 | -6.66 | -2.51 | -5.08 | -3.18 | 547 |
| 20261223/11 | 15 | 14 | 4.11 | -14.29 | -10.18 | -12.69 | -1.91 | 487 |
| 20261223/12 | 14 | 2 | 5.63 | 15.49 | 21.12 | 17.93 | -3.42 | 495 |
| 20261223/13 | 13 | 7 | 3.45 | -17.02 | -13.57 | -15.68 | -4.93 | 509 |
| 20261223/14 | 11 | 8 | 2.88 | -10.11 | -7.22 | -8.95 | -0.80 | 509 |
| 20261223/14 | 12 | 13 | 3.12 | -14.41 | -11.29 | -12.87 | -0.50 | 426 |
| 20261223/15 | 14 | 11 | 6.30 | -21.21 | -14.91 | -18.31 | -4.24 | 314 |
| 20261223/16 | 16 | 10 | 6.15 | 2.43 | 8.58 | 5.12 | -5.13 | 338 |
| 20261223/17 | 17 | 4 | 7.75 | 9.40 | 17.15 | 12.75 | -2.59 | 304 |
| 20261223/18 | 16 | 0 | 4.73 | 2.23 | 6.96 | 4.20 | +nan | 306 |
| 20261223/19 | 16 | 4 | 4.22 | -7.90 | -3.68 | -6.27 | -4.26 | 341 |
| 20261223/19 | 16 | 0 | 0.19 | 0.00 | 0.19 | 0.09 | +nan | 341 |
| 20261223/20 | 17 | 4 | 4.01 | -3.07 | 0.93 | -1.33 | -5.56 | 392 |
| 20261223/21 | 19 | 4 | 7.58 | -14.51 | -6.93 | -11.59 | -4.75 | 393 |
| 20261223/22 | 17 | 9 | 3.99 | 12.23 | 16.23 | 13.92 | +0.21 | 264 |
| 20261223/23 | 16 | 0 | 5.22 | 2.03 | 7.25 | 4.11 | +nan | 266 |
| 20261224/00 | 16 | 6 | 4.17 | 4.31 | 8.47 | 6.04 | -1.58 | 261 |
| 20261224/01 | 15 | 1 | 1.61 | -1.67 | -0.06 | -0.97 | +0.50 | 292 |
| 20261224/01 | 16 | 1 | 2.65 | -4.72 | -2.07 | -3.65 | -4.00 | 339 |
| 20261224/02 | 16 | 4 | 4.25 | -15.72 | -11.47 | -13.89 | -2.71 | 433 |
| 20261224/03 | 16 | 0 | 2.93 | -1.41 | 1.51 | -0.17 | +nan | 432 |
| 20261224/04 | 16 | 4 | 2.82 | -11.84 | -9.02 | -10.75 | +1.88 | 446 |
| 20261224/05 | 17 | 12 | 1.67 | -11.94 | -10.27 | -11.28 | -0.53 | 541 |
| 20261224/06 | 17 | 5 | 3.22 | 2.84 | 6.06 | 4.32 | -1.69 | 557 |
| 20261224/10 | 15 | 0 | 0.05 | 15.23 | 15.28 | 15.25 | +nan | 572 |
| 20261224/11 | 17 | 7 | 1.29 | -12.97 | -11.68 | -12.38 | -15.40 | 497 |
| 20261224/12 | 16 | 5 | 2.66 | -13.05 | -10.39 | -12.20 | -2.44 | 507 |
| 20261224/13 | 16 | 3 | 3.21 | -1.70 | 1.51 | -0.64 | -2.02 | 508 |
| 20261224/14 | 14 | 5 | 4.40 | 10.83 | 15.24 | 12.78 | -1.20 | 515 |
| 20261224/15 | 14 | 4 | 3.25 | -37.66 | -34.41 | -36.08 | -18.28 | 514 |
| 20261224/16 | 15 | 0 | 1.31 | -36.67 | -35.36 | -36.19 | +nan | 429 |
| 20261224/16 | 16 | 4 | 1.40 | -11.07 | -9.67 | -10.54 | -3.80 | 584 |
| 20261224/17 | 16 | 15 | 1.99 | 3.08 | 5.07 | 3.87 | -0.48 | 358 |
| 20261224/18 | 19 | 5 | 2.22 | 2.48 | 4.71 | 3.27 | +0.97 | 320 |
| 20261224/19 | 15 | 0 | 2.33 | 2.14 | 4.47 | 3.06 | +nan | 322 |
| 20261224/20 | 18 | 12 | 3.40 | -10.61 | -7.21 | -9.17 | -1.14 | 481 |
| 20261224/21 | 17 | 1 | 1.81 | 2.55 | 4.36 | 3.30 | -0.00 | 535 |
| 20261224/21 | 16 | 0 | 0.28 | -4.54 | -4.26 | -4.42 | +nan | 531 |
| 20261224/22 | 18 | 13 | 2.58 | -19.56 | -16.98 | -18.41 | +1.19 | 451 |
| 20261224/23 | 15 | 5 | 2.02 | -7.45 | -5.42 | -6.54 | -3.40 | 425 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.62 | -32.00 | -29.38 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.38 | -28.28 | -24.90 |
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 7.21 | -28.65 | -21.44 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.37 | -34.76 | -20.40 |
| Will Trump veto the chip export bill? | 14.94 | -34.37 | -19.44 |
| Will SpaceX have between 100-119 launches in 2027? | 1.03 | -16.50 | -15.47 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.89 | -32.88 | -14.99 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.31 | 3.11 | 7.42 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.79 | 3.91 | 8.71 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 10.32 | -0.08 | 10.24 |
| US x Iran effective ceasefire continues through December 25, 2026? | 4.44 | 10.41 | 14.86 |
| O/U 7.5 Rounds | 26.34 | -6.40 | 19.94 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 27.07 | 18.81 | 45.88 |
| Will 4 Jensen Huang affairs be reported by December 31? | 15.54 | 45.79 | 61.33 |