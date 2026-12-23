# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 79 (68.2 h of data).
- **Reward:** $377.27 (pessimistic $162.27, optimistic $535.64).
- **Fill PnL** (marked to mid): $-306.69 on 693 fills, $14,396 traded.
- **Net:** $70.58, pessimistic $-144.42. That is about $25 per day (pessimistic $-51).
- **Hours with a positive net:** 45 of 79.

- **Open inventory now:** $327.23 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $58.02, pessimistic $-156.98. Inventory at liquidation $314.67 against $327.23 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.06% (pessimistic -14.44%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $126.01 (pessimistic $54.23, optimistic $173.23).
- **Fill PnL** (marked to mid): $-97.12 on 170 fills, $3,018 traded.
- **Net:** $28.89, pessimistic $-42.89. That is about $35 per day (pessimistic $-52).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/05 | 11 | 23 | 5.53 | -29.25 | -23.72 | -26.99 | -2.70 | 323 |
| 20261222/06 | 11 | 11 | 6.89 | 3.60 | 10.49 | 7.09 | +0.03 | 408 |
| 20261222/07 | 12 | 6 | 5.96 | 0.67 | 6.64 | 2.92 | -3.44 | 361 |
| 20261222/08 | 13 | 12 | 5.32 | -19.22 | -13.90 | -17.18 | -1.87 | 492 |
| 20261222/09 | 10 | 1 | 3.34 | -2.65 | 0.69 | -1.47 | +0.50 | 475 |
| 20261222/10 | 10 | 3 | 0.95 | -1.48 | -0.53 | -1.05 | -0.12 | 550 |
| 20261222/10 | 10 | 5 | 3.29 | -10.96 | -7.67 | -9.65 | -1.50 | 494 |
| 20261222/11 | 9 | 2 | 3.06 | -8.32 | -5.26 | -7.16 | -3.10 | 361 |
| 20261222/12 | 13 | 20 | 7.96 | 2.07 | 10.02 | 5.95 | +0.73 | 341 |
| 20261222/13 | 12 | 13 | 7.83 | -26.13 | -18.30 | -22.23 | -0.01 | 390 |
| 20261222/14 | 15 | 16 | 7.17 | 17.26 | 24.43 | 20.67 | +0.58 | 486 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Trump veto the chip export bill? | 13.63 | -27.03 | -13.40 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.43 | -20.35 | -12.92 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.16 | -14.31 | -12.16 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.62 | -17.15 | -11.53 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.68 | -13.00 | -9.32 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 16.37 | -23.91 | -7.55 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 27.25 | -20.24 | 7.01 |
| Will Paul vs. Doumbe go the distance? | 8.28 | -0.32 | 7.96 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.60 | -4.14 | 8.45 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 10.48 | -0.80 | 9.68 |
| O/U 7.5 Rounds | 20.00 | -1.74 | 18.26 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.02 | 14.26 | 18.28 |
| Will 4 Jensen Huang affairs be reported by December 31? | 12.29 | 17.95 | 30.24 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 22.93 | 12.02 | 34.95 |