# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 51 (44.2 h of data).
- **Reward:** $233.47 (pessimistic $100.55, optimistic $334.94).
- **Fill PnL** (marked to mid): $-210.85 on 480 fills, $10,028 traded.
- **Net:** $22.62, pessimistic $-110.29. That is about $12 per day (pessimistic $-60).
- **Hours with a positive net:** 28 of 51.

- **Open inventory now:** $502.68 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $6.01, pessimistic $-126.90. Inventory at liquidation $486.07 against $502.68 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.26% (pessimistic -11.03%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $121.19 (pessimistic $52.55, optimistic $178.31).
- **Fill PnL** (marked to mid): $-76.63 on 272 fills, $6,265 traded.
- **Net:** $44.56, pessimistic $-24.08. That is about $53 per day (pessimistic $-29).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/03 | 11 | 6 | 3.55 | 4.31 | 7.86 | 5.88 | -10.43 | 157 |
| 20261221/04 | 10 | 5 | 3.39 | -4.46 | -1.07 | -2.83 | -5.81 | 146 |
| 20261221/04 | 10 | 3 | 1.85 | -0.40 | 1.45 | 0.42 | -0.49 | 201 |
| 20261221/05 | 8 | 8 | 5.40 | 12.24 | 17.64 | 14.74 | -3.13 | 119 |
| 20261221/06 | 9 | 23 | 4.62 | -42.06 | -37.44 | -39.89 | -4.93 | 357 |
| 20261221/07 | 9 | 8 | 2.71 | -1.37 | 1.34 | -0.10 | -3.41 | 326 |
| 20261221/08 | 8 | 14 | 4.68 | 2.28 | 6.96 | 4.68 | -3.21 | 447 |
| 20261221/09 | 8 | 4 | 5.25 | 2.56 | 7.81 | 5.12 | +0.66 | 424 |
| 20261221/10 | 5 | 0 | 0.39 | 1.32 | 1.71 | 1.49 | +nan | 426 |
| 20261221/10 | 9 | 15 | 3.46 | -4.83 | -1.37 | -3.28 | -1.75 | 491 |
| 20261221/11 | 7 | 0 | 2.32 | 1.31 | 3.62 | 2.35 | +nan | 370 |
| 20261221/12 | 10 | 2 | 3.00 | 2.70 | 5.70 | 3.98 | -1.25 | 229 |
| 20261221/13 | 9 | 3 | 3.59 | -4.73 | -1.15 | -3.19 | -3.00 | 353 |
| 20261221/14 | 10 | 6 | 3.87 | -4.19 | -0.33 | -2.68 | -3.50 | 372 |
| 20261221/15 | 10 | 1 | 3.38 | -2.22 | 1.16 | -0.87 | -12.00 | 329 |
| 20261221/15 | 9 | 0 | 2.01 | 0.60 | 2.61 | 1.38 | +nan | 330 |
| 20261221/16 | 11 | 10 | 5.32 | -19.76 | -14.44 | -17.46 | -2.71 | 314 |
| 20261221/17 | 11 | 2 | 5.38 | -15.65 | -10.26 | -13.41 | -20.83 | 343 |
| 20261221/18 | 9 | 2 | 4.16 | 0.61 | 4.76 | 2.19 | +1.48 | 253 |
| 20261221/19 | 12 | 5 | 3.33 | -1.82 | 1.51 | -0.35 | -1.73 | 372 |
| 20261221/20 | 11 | 15 | 5.33 | 4.93 | 10.26 | 7.05 | -0.91 | 259 |
| 20261221/23 | 12 | 3 | 5.83 | -0.40 | 5.43 | 1.73 | +0.12 | 201 |
| 20261222/00 | 10 | 7 | 4.97 | -8.53 | -3.56 | -6.56 | -0.02 | 245 |
| 20261222/01 | 12 | 11 | 5.58 | -10.33 | -4.75 | -8.12 | -1.61 | 334 |
| 20261222/02 | 12 | 7 | 4.32 | -5.06 | -0.74 | -3.27 | +0.05 | 415 |
| 20261222/03 | 11 | 6 | 6.04 | -1.29 | 4.75 | 1.55 | +0.93 | 418 |
| 20261222/04 | 10 | 7 | 3.89 | 5.22 | 9.10 | 6.53 | -1.21 | 495 |
| 20261222/04 | 9 | 4 | 1.81 | 24.12 | 25.93 | 24.88 | +0.29 | 496 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.96 | -17.15 | -13.19 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.16 | -14.31 | -12.16 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.68 | -13.00 | -9.32 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.35 | -13.01 | -8.67 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 16.37 | -23.91 | -7.54 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.64 | -9.59 | -4.95 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 7.46 | -2.60 | 4.87 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.96 | -0.01 | 4.95 |
| Daniel Ortega out as leader of Nicaragua by December 31, 2027? | 2.59 | 3.07 | 5.67 |
| Will Paul vs. Doumbe go the distance? | 6.00 | 0.00 | 6.00 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 5.64 | 5.47 | 11.12 |
| Will 4 Jensen Huang affairs be reported by December 31? | 8.04 | 7.27 | 15.30 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.02 | 14.26 | 18.28 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 17.03 | 16.08 | 33.11 |