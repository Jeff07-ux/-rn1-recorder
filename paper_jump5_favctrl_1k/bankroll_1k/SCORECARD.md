# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 129 (111.2 h of data).
- **Reward:** $552.75 (pessimistic $234.04, optimistic $776.15).
- **Fill PnL** (marked to mid): $-548.89 on 951 fills, $19,030 traded.
- **Net:** $3.86, pessimistic $-314.84. That is about $1 per day (pessimistic $-68).
- **Hours with a positive net:** 68 of 129.

- **Open inventory now:** $374.62 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-9.71, pessimistic $-328.41. Inventory at liquidation $361.05 against $374.62 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.39% (pessimistic -31.48%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $88.87 (pessimistic $35.25, optimistic $118.37).
- **Fill PnL** (marked to mid): $-89.15 on 122 fills, $2,307 traded.
- **Net:** $-0.27, pessimistic $-53.90. That is about $-0 per day (pessimistic $-62).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/01 | 15 | 1 | 1.95 | -0.89 | 1.06 | 0.10 | +0.50 | 359 |
| 20261224/01 | 16 | 4 | 2.46 | -4.70 | -2.25 | -3.73 | -1.93 | 423 |
| 20261224/02 | 16 | 4 | 3.67 | -13.50 | -9.83 | -11.88 | -2.71 | 518 |
| 20261224/03 | 16 | 1 | 2.46 | -3.85 | -1.39 | -2.88 | +0.50 | 517 |
| 20261224/04 | 17 | 5 | 3.51 | -14.55 | -11.04 | -13.03 | +1.17 | 533 |
| 20261224/05 | 17 | 7 | 2.18 | -15.57 | -13.39 | -14.71 | -0.89 | 515 |
| 20261224/06 | 18 | 2 | 2.33 | 7.63 | 9.97 | 8.71 | +0.21 | 492 |
| 20261224/10 | 16 | 0 | 0.12 | 21.47 | 21.60 | 21.55 | +nan | 514 |
| 20261224/11 | 16 | 7 | 3.79 | -22.00 | -18.21 | -20.18 | -15.40 | 524 |
| 20261224/12 | 14 | 8 | 3.53 | -9.39 | -5.86 | -8.26 | -2.40 | 515 |
| 20261224/13 | 16 | 2 | 4.42 | -2.38 | 2.04 | -0.92 | -1.78 | 505 |
| 20261224/14 | 15 | 5 | 4.43 | 8.72 | 13.15 | 10.74 | -1.20 | 491 |
| 20261224/15 | 16 | 12 | 3.46 | -38.48 | -35.02 | -36.93 | -7.71 | 565 |
| 20261224/16 | 15 | 3 | 1.66 | -37.52 | -35.86 | -36.91 | +1.07 | 515 |
| 20261224/16 | 15 | 2 | 4.12 | -4.29 | -0.17 | -2.89 | -0.32 | 499 |
| 20261224/17 | 17 | 15 | 3.27 | 3.92 | 7.20 | 5.29 | -0.58 | 303 |
| 20261224/18 | 19 | 9 | 4.37 | 5.76 | 10.13 | 7.43 | +1.15 | 275 |
| 20261224/19 | 15 | 2 | 3.62 | 3.80 | 7.42 | 5.23 | -1.71 | 298 |
| 20261224/20 | 19 | 3 | 4.05 | -5.74 | -1.69 | -3.93 | -2.06 | 338 |
| 20261224/21 | 18 | 2 | 3.42 | -2.05 | 1.37 | -0.57 | +0.50 | 394 |
| 20261224/21 | 18 | 0 | 0.58 | -2.55 | -1.97 | -2.27 | +nan | 391 |
| 20261224/22 | 20 | 19 | 4.57 | -13.20 | -8.63 | -11.03 | +0.50 | 312 |
| 20261224/23 | 16 | 6 | 3.80 | -16.48 | -12.68 | -14.74 | -3.44 | 393 |
| 20261225/00 | 14 | 8 | 3.16 | -1.86 | 1.30 | -0.54 | -2.35 | 432 |
| 20261225/01 | 12 | 2 | 2.84 | -3.58 | -0.74 | -2.35 | -1.37 | 367 |
| 20261225/02 | 14 | 10 | 5.38 | -5.60 | -0.22 | -4.14 | -3.05 | 385 |
| 20261225/03 | 13 | 0 | 1.93 | -2.82 | -0.89 | -2.17 | +nan | 366 |
| 20261225/03 | 12 | 0 | 4.55 | 7.51 | 12.06 | 8.52 | +nan | 352 |
| 20261225/04 | 12 | 1 | 3.16 | -6.75 | -3.58 | -5.97 | +0.55 | 341 |
| 20261225/05 | 13 | 9 | 4.70 | -15.21 | -10.50 | -13.38 | -2.45 | 439 |
| 20261225/06 | 13 | 6 | 4.02 | -4.05 | -0.02 | -2.39 | -1.85 | 477 |
| 20261225/07 | 14 | 5 | 6.19 | 6.83 | 13.02 | 9.51 | -1.68 | 497 |
| 20261225/08 | 12 | 3 | 2.37 | -3.80 | -1.43 | -2.91 | +0.84 | 469 |
| 20261225/08 | 11 | 2 | 1.37 | 2.91 | 4.28 | 3.39 | +1.00 | 448 |
| 20261225/09 | 11 | 8 | 2.97 | -18.93 | -15.97 | -17.69 | -2.45 | 410 |
| 20261225/10 | 13 | 2 | 4.48 | -1.15 | 3.34 | 0.54 | -2.75 | 432 |
| 20261225/11 | 14 | 1 | 6.72 | 1.16 | 7.88 | 4.33 | -2.00 | 424 |
| 20261225/12 | 13 | 13 | 6.17 | 8.97 | 15.13 | 11.49 | -3.40 | 422 |
| 20261225/13 | 14 | 0 | 4.09 | 2.82 | 6.91 | 4.41 | +nan | 425 |
| 20261225/17 | 14 | 0 | 1.56 | -9.71 | -8.15 | -9.26 | +nan | 416 |
| 20261225/18 | 16 | 0 | 3.73 | -5.75 | -2.02 | -4.29 | +nan | 403 |
| 20261225/19 | 16 | 3 | 3.44 | -1.78 | 1.66 | -0.43 | -0.50 | 394 |
| 20261225/20 | 17 | 1 | 3.41 | 0.93 | 4.34 | 2.30 | +2.00 | 368 |
| 20261225/21 | 16 | 4 | 3.87 | -26.59 | -22.72 | -24.00 | -6.13 | 404 |
| 20261225/22 | 16 | 15 | 3.45 | -0.71 | 2.74 | 0.81 | -0.59 | 440 |
| 20261225/22 | 15 | 0 | 0.36 | 0.15 | 0.51 | 0.28 | +nan | 440 |
| 20261225/23 | 15 | 24 | 4.16 | -9.01 | -4.85 | -7.28 | -0.04 | 372 |
| 20261226/00 | 18 | 13 | 3.97 | -5.00 | -1.04 | -3.21 | -2.37 | 375 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.33 | -32.00 | -28.67 |
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.25 | -28.40 | -24.15 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.27 | -28.28 | -24.01 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.80 | -28.65 | -19.85 |
| Will Trump veto the chip export bill? | 13.63 | -27.03 | -13.40 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.43 | -20.35 | -12.92 |
| Will Doumbe win by KO/TKO/DQ? | 12.84 | -25.25 | -12.41 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.60 | -4.14 | 8.45 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 13.86 | -2.02 | 11.84 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.02 | 14.26 | 18.28 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 42.25 | -18.56 | 23.69 |
| Will Paul vs. Doumbe go the distance? | 8.84 | 18.14 | 26.98 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 32.16 | -1.83 | 30.33 |
| O/U 7.5 Rounds | 25.72 | 17.75 | 43.47 |
| Will 4 Jensen Huang affairs be reported by December 31? | 17.17 | 34.15 | 51.32 |