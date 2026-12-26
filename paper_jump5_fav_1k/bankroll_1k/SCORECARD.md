# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 144 (124.3 h of data).
- **Reward:** $496.47 (pessimistic $207.60, optimistic $713.06).
- **Fill PnL** (marked to mid): $-487.85 on 1,148 fills, $22,217 traded.
- **Net:** $8.62, pessimistic $-280.24. That is about $2 per day (pessimistic $-54).
- **Hours with a positive net:** 78 of 144.

- **Open inventory now:** $529.04 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-1.83, pessimistic $-290.69. Inventory at liquidation $518.59 against $529.04 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.86% (pessimistic -28.02%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $71.19 (pessimistic $30.75, optimistic $102.40).
- **Fill PnL** (marked to mid): $-74.62 on 323 fills, $6,033 traded.
- **Net:** $-3.44, pessimistic $-43.88. That is about $-4 per day (pessimistic $-51).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/16 | 16 | 4 | 1.40 | -11.07 | -9.67 | -10.54 | -3.80 | 584 |
| 20261224/17 | 16 | 15 | 1.99 | 3.08 | 5.07 | 3.87 | -0.48 | 358 |
| 20261224/18 | 19 | 5 | 2.22 | 2.48 | 4.71 | 3.27 | +0.97 | 320 |
| 20261224/19 | 15 | 0 | 2.33 | 2.14 | 4.47 | 3.06 | +nan | 322 |
| 20261224/20 | 18 | 12 | 3.40 | -10.61 | -7.21 | -9.17 | -1.14 | 481 |
| 20261224/21 | 17 | 1 | 1.81 | 2.55 | 4.36 | 3.30 | -0.00 | 535 |
| 20261224/21 | 16 | 0 | 0.28 | -4.54 | -4.26 | -4.42 | +nan | 531 |
| 20261224/22 | 18 | 13 | 2.58 | -19.56 | -16.98 | -18.41 | +1.19 | 451 |
| 20261224/23 | 15 | 5 | 2.02 | -7.45 | -5.42 | -6.54 | -3.40 | 425 |
| 20261225/00 | 15 | 1 | 1.91 | 19.09 | 21.01 | 19.87 | -2.50 | 477 |
| 20261225/01 | 13 | 4 | 1.91 | 1.06 | 2.98 | 1.82 | -0.36 | 339 |
| 20261225/02 | 15 | 0 | 2.47 | -0.07 | 2.40 | 0.91 | +nan | 339 |
| 20261225/03 | 14 | 0 | 1.40 | -1.77 | -0.37 | -1.37 | +nan | 337 |
| 20261225/03 | 14 | 0 | 2.78 | -0.75 | 2.03 | 0.05 | +nan | 303 |
| 20261225/04 | 14 | 0 | 2.56 | -0.66 | 1.90 | -0.14 | +nan | 302 |
| 20261225/05 | 14 | 9 | 2.74 | -4.91 | -2.17 | -3.82 | -1.30 | 471 |
| 20261225/06 | 14 | 11 | 2.57 | -8.14 | -5.58 | -7.10 | -0.34 | 437 |
| 20261225/07 | 15 | 3 | 3.84 | 4.70 | 8.54 | 6.33 | -2.24 | 466 |
| 20261225/08 | 13 | 1 | 1.17 | 9.59 | 10.76 | 10.01 | +1.00 | 451 |
| 20261225/08 | 13 | 2 | 0.79 | 2.72 | 3.51 | 3.01 | +1.00 | 430 |
| 20261225/09 | 13 | 6 | 2.45 | -8.84 | -6.38 | -7.85 | -1.51 | 386 |
| 20261225/10 | 15 | 2 | 2.96 | -0.70 | 2.25 | 0.43 | -1.92 | 407 |
| 20261225/11 | 15 | 1 | 4.37 | 1.43 | 5.79 | 3.10 | -2.00 | 400 |
| 20261225/12 | 14 | 8 | 4.09 | 4.93 | 9.02 | 6.59 | -3.15 | 417 |
| 20261225/13 | 15 | 0 | 1.96 | 2.67 | 4.63 | 3.43 | +nan | 420 |
| 20261225/17 | 15 | 0 | 1.62 | -7.69 | -6.07 | -7.09 | +nan | 412 |
| 20261225/18 | 16 | 0 | 3.91 | -4.29 | -0.38 | -2.77 | +nan | 404 |
| 20261225/19 | 16 | 4 | 2.84 | -2.30 | 0.54 | -1.20 | -0.67 | 415 |
| 20261225/20 | 16 | 1 | 2.78 | 2.02 | 4.80 | 3.18 | +2.00 | 390 |
| 20261225/21 | 16 | 2 | 3.35 | -29.21 | -25.86 | -27.02 | -8.75 | 424 |
| 20261225/22 | 16 | 21 | 2.60 | -1.39 | 1.20 | -0.25 | +0.34 | 411 |
| 20261225/22 | 15 | 12 | 0.88 | 3.80 | 4.68 | 4.15 | +0.56 | 487 |
| 20261225/23 | 15 | 20 | 3.00 | 7.10 | 10.10 | 8.37 | -0.35 | 513 |
| 20261226/00 | 17 | 40 | 3.64 | -12.62 | -8.98 | -10.96 | -0.66 | 505 |
| 20261226/01 | 17 | 30 | 5.03 | 5.76 | 10.79 | 8.36 | -0.03 | 410 |
| 20261226/02 | 16 | 31 | 7.03 | -2.94 | 4.09 | 0.38 | +0.16 | 375 |
| 20261226/03 | 17 | 27 | 4.64 | 3.31 | 7.95 | 5.33 | -0.01 | 416 |
| 20261226/04 | 20 | 1 | 1.16 | -0.64 | 0.52 | -0.17 | -2.50 | 427 |
| 20261226/04 | 20 | 15 | 2.72 | -4.15 | -1.43 | -3.04 | -0.34 | 454 |
| 20261226/05 | 20 | 16 | 4.33 | -1.70 | 2.63 | 0.06 | -1.32 | 410 |
| 20261226/06 | 21 | 13 | 4.08 | 5.76 | 9.85 | 7.42 | -0.15 | 453 |
| 20261226/07 | 20 | 37 | 4.39 | -7.46 | -3.07 | -5.67 | -1.55 | 346 |
| 20261226/08 | 22 | 17 | 1.88 | 6.80 | 8.68 | 7.54 | -1.24 | 328 |
| 20261226/09 | 19 | 7 | 1.93 | 1.60 | 3.54 | 2.31 | -0.39 | 455 |
| 20261226/09 | 20 | 3 | 0.77 | -0.05 | 0.71 | 0.22 | -0.11 | 306 |
| 20261226/10 | 20 | 12 | 2.85 | -5.11 | -2.26 | -3.93 | -1.09 | 446 |
| 20261226/11 | 21 | 5 | 1.98 | 13.15 | 15.12 | 13.88 | +0.80 | 430 |
| 20261226/12 | 22 | 9 | 1.83 | -47.07 | -45.23 | -46.39 | -7.37 | 529 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.62 | -32.00 | -29.38 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.94 | -30.40 | -26.46 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.38 | -28.28 | -24.90 |
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| US strike on Cuba by December 31? | 6.13 | -27.63 | -21.50 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 7.21 | -28.65 | -21.44 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.37 | -34.76 | -20.39 |
| Will Trump veto the chip export bill? | 14.94 | -34.37 | -19.44 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.79 | 3.91 | 8.71 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 10.32 | -0.08 | 10.24 |
| US x Iran effective ceasefire continues through December 25, 2026? | 4.44 | 10.41 | 14.86 |
| US x Cuba military clash in 2026? | 2.69 | 17.31 | 19.99 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 31.22 | 12.10 | 43.33 |
| O/U 7.5 Rounds | 26.34 | 17.40 | 43.74 |
| Will 4 Jensen Huang affairs be reported by December 31? | 18.71 | 41.00 | 59.72 |