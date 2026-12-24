# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 90 (77.2 h of data).
- **Reward:** $411.40 (pessimistic $177.35, optimistic $587.05).
- **Fill PnL** (marked to mid): $-348.00 on 733 fills, $15,016 traded.
- **Net:** $63.40, pessimistic $-170.65. That is about $20 per day (pessimistic $-53).
- **Hours with a positive net:** 50 of 90.

- **Open inventory now:** $524.10 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $16.00, pessimistic $-218.05. Inventory at liquidation $476.70 against $524.10 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +6.34% (pessimistic -17.06%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.1 h of data).
- **Reward:** $99.29 (pessimistic $43.74, optimistic $141.41).
- **Fill PnL** (marked to mid): $-90.19 on 111 fills, $1,697 traded.
- **Net:** $9.10, pessimistic $-46.45. That is about $11 per day (pessimistic $-55).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/15 | 14 | 4 | 5.26 | -21.48 | -16.23 | -19.16 | -2.07 | 484 |
| 20261222/15 | 12 | 18 | 2.03 | -4.59 | -2.56 | -3.78 | -1.36 | 586 |
| 20261222/16 | 13 | 35 | 4.52 | 26.10 | 30.62 | 28.00 | -0.78 | 309 |
| 20261222/17 | 15 | 22 | 9.90 | -1.84 | 8.06 | 2.96 | -0.66 | 319 |
| 20261222/18 | 17 | 7 | 8.59 | -21.56 | -12.97 | -18.13 | -0.97 | 410 |
| 20261222/19 | 14 | 22 | 7.59 | 3.45 | 11.04 | 6.59 | -2.69 | 344 |
| 20261222/20 | 16 | 10 | 5.56 | 3.29 | 8.85 | 5.60 | +0.33 | 265 |
| 20261222/20 | 18 | 0 | 0.08 | -0.33 | -0.24 | -0.29 | +nan | 264 |
| 20261222/21 | 15 | 18 | 4.31 | -8.25 | -3.93 | -6.46 | -0.44 | 503 |
| 20261222/22 | 15 | 5 | 2.96 | -0.82 | 2.14 | 0.41 | -1.32 | 400 |
| 20261222/23 | 14 | 16 | 4.37 | 10.06 | 14.43 | 12.01 | -1.16 | 492 |
| 20261223/00 | 14 | 12 | 4.66 | 4.73 | 9.39 | 6.76 | +0.30 | 590 |
| 20261223/01 | 13 | 10 | 5.80 | -12.70 | -6.90 | -10.41 | -0.61 | 441 |
| 20261223/02 | 13 | 13 | 4.18 | -18.34 | -14.16 | -16.55 | -1.61 | 307 |
| 20261223/03 | 15 | 0 | 1.19 | 8.70 | 9.88 | 9.18 | +nan | 315 |
| 20261223/04 | 14 | 11 | 4.88 | 9.07 | 13.95 | 11.02 | -1.06 | 286 |
| 20261223/05 | 13 | 5 | 7.81 | -19.24 | -11.43 | -16.09 | -0.65 | 425 |
| 20261223/06 | 12 | 32 | 9.42 | -32.95 | -23.53 | -29.18 | -2.77 | 414 |
| 20261223/07 | 11 | 8 | 5.63 | 6.86 | 12.49 | 8.99 | +0.60 | 300 |
| 20261223/08 | 12 | 5 | 7.18 | 3.28 | 10.47 | 6.43 | +0.65 | 345 |
| 20261223/09 | 11 | 0 | 1.51 | 0.71 | 2.23 | 1.45 | +nan | 346 |
| 20261223/09 | 15 | 8 | 4.77 | 3.95 | 8.72 | 5.87 | -0.31 | 448 |
| 20261223/10 | 15 | 7 | 7.69 | -11.27 | -3.58 | -7.80 | -3.81 | 436 |
| 20261223/11 | 12 | 10 | 6.58 | 1.02 | 7.60 | 4.01 | +0.74 | 462 |
| 20261223/12 | 13 | 2 | 6.17 | 5.29 | 11.45 | 7.85 | -0.71 | 503 |
| 20261223/13 | 14 | 8 | 5.83 | -19.34 | -13.51 | -16.98 | -12.71 | 489 |
| 20261223/14 | 12 | 8 | 2.93 | -9.57 | -6.64 | -8.30 | -0.55 | 464 |
| 20261223/14 | 14 | 16 | 4.01 | -5.33 | -1.32 | -3.39 | -0.48 | 399 |
| 20261223/15 | 15 | 8 | 6.25 | -10.28 | -4.04 | -7.39 | -3.73 | 305 |
| 20261223/16 | 16 | 6 | 4.37 | -10.64 | -6.27 | -8.64 | -5.50 | 393 |
| 20261223/17 | 17 | 5 | 5.94 | 11.24 | 17.18 | 13.95 | -2.49 | 362 |
| 20261223/18 | 17 | 0 | 6.01 | 2.83 | 8.84 | 5.64 | +nan | 365 |
| 20261223/19 | 16 | 3 | 5.08 | -4.42 | 0.66 | -2.25 | -0.46 | 390 |
| 20261223/19 | 15 | 0 | 0.16 | 0.16 | 0.32 | 0.24 | +nan | 390 |
| 20261223/20 | 15 | 2 | 4.61 | -3.69 | 0.92 | -1.65 | -9.95 | 446 |
| 20261223/21 | 16 | 6 | 8.03 | -11.91 | -3.88 | -8.56 | -12.03 | 341 |
| 20261223/22 | 14 | 7 | 5.77 | 6.78 | 12.56 | 9.28 | +0.52 | 327 |
| 20261223/23 | 15 | 1 | 6.20 | 3.03 | 9.23 | 5.65 | -9.00 | 284 |
| 20261224/00 | 16 | 8 | 5.46 | 1.61 | 7.07 | 4.16 | -0.38 | 328 |
| 20261224/01 | 15 | 1 | 1.95 | -0.89 | 1.06 | 0.10 | +0.50 | 359 |
| 20261224/01 | 16 | 4 | 2.46 | -4.70 | -2.25 | -3.73 | -1.93 | 423 |
| 20261224/02 | 16 | 4 | 3.67 | -13.50 | -9.83 | -11.88 | -2.71 | 518 |
| 20261224/03 | 16 | 1 | 2.46 | -3.85 | -1.39 | -2.88 | +0.50 | 517 |
| 20261224/04 | 17 | 5 | 3.51 | -14.55 | -11.04 | -13.03 | +1.17 | 533 |
| 20261224/05 | 17 | 7 | 2.18 | -15.57 | -13.39 | -14.71 | -0.89 | 515 |
| 20261224/06 | 18 | 2 | 2.33 | 7.63 | 9.97 | 8.71 | +0.21 | 492 |
| 20261224/10 | 16 | 0 | 0.12 | 21.47 | 21.60 | 21.55 | +nan | 514 |
| 20261224/11 | 16 | 7 | 3.79 | -22.00 | -18.21 | -20.18 | -15.40 | 524 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.80 | -28.65 | -19.85 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.57 | -16.00 | -13.43 |
| Will Trump veto the chip export bill? | 13.63 | -27.03 | -13.40 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.43 | -20.35 | -12.92 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.16 | -14.31 | -12.16 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.68 | -13.00 | -9.32 |
| Will PPI YoY be 5.2% or less in December? | 2.88 | -12.00 | -9.12 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 18.78 | -10.61 | 8.17 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.60 | -4.14 | 8.45 |
| Will Paul vs. Doumbe go the distance? | 8.50 | 2.26 | 10.76 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 13.86 | -2.02 | 11.84 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.02 | 14.26 | 18.28 |
| O/U 7.5 Rounds | 22.09 | 0.05 | 22.14 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 25.12 | 8.26 | 33.39 |
| Will 4 Jensen Huang affairs be reported by December 31? | 13.83 | 24.16 | 37.99 |