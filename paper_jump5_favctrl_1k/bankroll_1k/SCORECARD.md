# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 68 (59.1 h of data).
- **Reward:** $324.11 (pessimistic $138.53, optimistic $461.96).
- **Fill PnL** (marked to mid): $-271.86 on 632 fills, $13,477 traded.
- **Net:** $52.25, pessimistic $-133.33. That is about $21 per day (pessimistic $-54).
- **Hours with a positive net:** 39 of 68.

- **Open inventory now:** $488.85 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $32.98, pessimistic $-152.60. Inventory at liquidation $469.58 against $488.85 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +5.23% (pessimistic -13.33%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $131.19 (pessimistic $55.36, optimistic $188.41).
- **Fill PnL** (marked to mid): $-60.14 on 266 fills, $6,205 traded.
- **Net:** $71.05, pessimistic $-4.77. That is about $82 per day (pessimistic $-5).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.43 | -20.35 | -12.92 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.24 | -17.15 | -12.91 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.16 | -14.31 | -12.16 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.68 | -13.00 | -9.32 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 16.37 | -23.91 | -7.55 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.64 | -9.59 | -4.95 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 25.56 | -19.22 | 6.34 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 7.72 | 0.00 | 7.72 |
| Will Paul vs. Doumbe go the distance? | 7.90 | -0.06 | 7.84 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.60 | -4.14 | 8.45 |
| O/U 7.5 Rounds | 14.27 | -0.25 | 14.02 |
| Will 4 Jensen Huang affairs be reported by December 31? | 10.87 | 5.84 | 16.71 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.02 | 14.26 | 18.28 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 20.02 | -0.87 | 19.15 |