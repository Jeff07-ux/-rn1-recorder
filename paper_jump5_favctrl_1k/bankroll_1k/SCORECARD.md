# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 143 (123.3 h of data).
- **Reward:** $615.26 (pessimistic $261.00, optimistic $869.81).
- **Fill PnL** (marked to mid): $-627.53 on 1,228 fills, $24,224 traded.
- **Net:** $-12.27, pessimistic $-366.53. That is about $-2 per day (pessimistic $-71).
- **Hours with a positive net:** 78 of 143.

- **Open inventory now:** $405.43 across 20 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-17.94, pessimistic $-372.20. Inventory at liquidation $399.76 against $405.43 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -1.23% (pessimistic -36.65%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $94.55 (pessimistic $40.95, optimistic $138.54).
- **Fill PnL** (marked to mid): $-133.29 on 337 fills, $6,444 traded.
- **Net:** $-38.75, pessimistic $-92.34. That is about $-45 per day (pessimistic $-106).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261226/01 | 17 | 52 | 8.31 | -2.36 | 5.95 | 1.84 | +0.19 | 473 |
| 20261226/02 | 16 | 31 | 8.40 | -6.98 | 1.42 | -2.89 | +0.24 | 391 |
| 20261226/03 | 17 | 26 | 7.36 | 0.35 | 7.71 | 3.50 | -0.40 | 370 |
| 20261226/04 | 20 | 2 | 1.40 | -0.26 | 1.14 | 0.28 | -0.80 | 388 |
| 20261226/04 | 22 | 29 | 4.49 | -15.36 | -10.87 | -13.42 | -1.69 | 465 |
| 20261226/05 | 22 | 15 | 5.69 | 0.11 | 5.80 | 2.51 | -0.49 | 400 |
| 20261226/06 | 22 | 16 | 4.81 | 5.07 | 9.88 | 6.95 | +0.13 | 473 |
| 20261226/07 | 20 | 35 | 5.45 | -13.84 | -8.39 | -11.59 | -1.70 | 354 |
| 20261226/08 | 23 | 20 | 2.67 | -0.81 | 1.85 | 0.23 | -0.69 | 305 |
| 20261226/09 | 20 | 14 | 3.38 | 6.73 | 10.10 | 8.00 | -0.08 | 308 |
| 20261226/09 | 21 | 5 | 0.86 | 6.07 | 6.93 | 6.40 | +0.75 | 310 |
| 20261226/10 | 21 | 11 | 3.64 | -9.69 | -6.04 | -8.09 | -2.07 | 398 |
| 20261226/11 | 22 | 9 | 3.35 | 2.85 | 6.19 | 4.04 | -0.64 | 454 |
| 20261226/12 | 22 | 12 | 2.71 | -50.52 | -47.80 | -49.45 | -0.25 | 405 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.33 | -32.00 | -28.67 |
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.25 | -28.40 | -24.15 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.27 | -28.28 | -24.01 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.80 | -28.65 | -19.85 |
| US strike on Cuba by December 31? | 15.27 | -31.48 | -16.20 |
| Will Trump veto the chip export bill? | 13.63 | -27.03 | -13.40 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.43 | -20.35 | -12.92 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 13.86 | -2.02 | 11.84 |
| US x Cuba military clash in 2026? | 3.93 | 11.41 | 15.34 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.02 | 14.26 | 18.28 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 42.89 | -24.02 | 18.87 |
| Will Paul vs. Doumbe go the distance? | 8.84 | 18.14 | 26.98 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.18 | -3.70 | 29.48 |
| O/U 7.5 Rounds | 25.72 | 17.75 | 43.47 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.07 | 30.54 | 49.61 |