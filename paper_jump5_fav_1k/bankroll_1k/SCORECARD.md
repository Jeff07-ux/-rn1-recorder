# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 214 (184.6 h of data).
- **Reward:** $783.31 (pessimistic $326.91, optimistic $1,101.12).
- **Fill PnL** (marked to mid): $-509.22 on 2,167 fills, $40,611 traded.
- **Net:** $274.09, pessimistic $-182.31. That is about $36 per day (pessimistic $-24).
- **Hours with a positive net:** 130 of 214.

- **Open inventory now:** $514.67 across 22 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $265.17, pessimistic $-191.23. Inventory at liquidation $505.75 against $514.67 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +27.41% (pessimistic -18.23%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $102.59 (pessimistic $41.66, optimistic $152.09).
- **Fill PnL** (marked to mid): $-10.11 on 314 fills, $6,032 traded.
- **Net:** $92.47, pessimistic $31.54. That is about $109 per day (pessimistic $37).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/10 | 0 | 0 | 0.00 | -1.50 | -1.50 | -1.50 | +nan | 264 |
| 20261227/10 | 24 | 36 | 3.50 | -5.15 | -1.65 | -3.49 | -1.42 | 226 |
| 20261227/11 | 24 | 36 | 3.71 | 11.04 | 14.74 | 12.55 | -0.03 | 279 |
| 20261227/12 | 24 | 51 | 12.37 | 21.41 | 33.78 | 27.13 | +0.35 | 465 |
| 20261227/13 | 25 | 34 | 7.66 | -0.19 | 7.47 | 2.29 | +0.32 | 302 |
| 20261227/14 | 24 | 19 | 13.08 | 24.12 | 37.20 | 30.09 | -0.37 | 220 |
| 20261227/15 | 24 | 12 | 5.16 | 0.60 | 5.76 | 2.81 | +0.06 | 255 |
| 20261227/15 | 24 | 35 | 10.22 | -11.35 | -1.13 | -6.19 | +1.47 | 337 |
| 20261227/16 | 25 | 44 | 16.41 | 17.76 | 34.17 | 26.83 | -0.35 | 335 |
| 20261227/17 | 26 | 39 | 11.29 | 3.27 | 14.55 | 7.89 | -0.76 | 326 |
| 20261227/18 | 25 | 55 | 8.55 | -97.75 | -89.19 | -94.27 | +0.73 | 306 |
| 20261227/19 | 26 | 32 | 3.84 | -19.48 | -15.63 | -18.38 | -1.45 | 313 |
| 20261227/20 | 25 | 9 | 2.17 | 5.09 | 7.26 | 5.91 | -1.62 | 326 |
| 20261227/20 | 24 | 2 | 0.65 | 0.25 | 0.90 | 0.51 | +0.79 | 324 |
| 20261227/21 | 26 | 5 | 2.41 | 6.14 | 8.55 | 7.05 | +1.17 | 296 |
| 20261227/22 | 27 | 10 | 2.85 | -3.81 | -0.97 | -2.94 | -1.22 | 377 |
| 20261227/23 | 25 | 10 | 1.94 | 0.67 | 2.61 | 1.44 | -1.18 | 382 |
| 20261228/00 | 24 | 22 | 2.61 | -5.35 | -2.74 | -4.40 | -0.99 | 304 |
| 20261228/01 | 23 | 6 | 4.77 | 11.77 | 16.54 | 13.87 | +1.15 | 317 |
| 20261228/02 | 23 | 3 | 0.64 | -0.85 | -0.21 | -0.58 | -1.34 | 304 |
| 20261228/08 | 18 | 25 | 5.40 | 3.33 | 8.73 | 5.11 | -1.19 | 325 |
| 20261228/09 | 20 | 10 | 4.08 | -6.84 | -2.76 | -4.91 | -0.02 | 338 |
| 20261228/10 | 22 | 22 | 4.83 | 13.06 | 17.89 | 14.88 | +0.62 | 370 |
| 20261228/11 | 22 | 15 | 9.36 | -0.79 | 8.57 | 2.54 | +0.21 | 460 |
| 20261228/12 | 23 | 26 | 9.12 | 16.63 | 25.75 | 20.29 | -0.64 | 430 |
| 20261228/13 | 22 | 23 | 2.52 | 9.08 | 11.60 | 10.08 | -0.31 | 371 |
| 20261228/13 | 24 | 5 | 0.35 | 0.04 | 0.39 | 0.17 | -2.41 | 398 |
| 20261228/14 | 24 | 35 | 2.42 | 5.77 | 8.19 | 6.79 | +1.59 | 472 |
| 20261228/15 | 25 | 35 | 2.14 | 14.29 | 16.42 | 15.09 | -0.77 | 453 |
| 20261228/16 | 26 | 15 | 2.77 | -40.56 | -37.79 | -39.42 | -4.25 | 492 |
| 20261228/17 | 26 | 5 | 4.93 | -4.26 | 0.67 | -2.37 | -3.23 | 506 |
| 20261228/18 | 26 | 19 | 8.57 | -16.18 | -7.61 | -12.38 | -2.27 | 508 |
| 20261228/19 | 25 | 0 | 0.91 | 1.41 | 2.32 | 1.77 | +nan | 497 |
| 20261228/19 | 25 | 11 | 8.86 | 4.81 | 13.67 | 8.87 | -0.95 | 535 |
| 20261228/20 | 22 | 15 | 3.89 | 0.67 | 4.55 | 2.20 | +0.25 | 650 |
| 20261228/21 | 24 | 9 | 6.03 | -6.34 | -0.31 | -3.64 | -1.47 | 440 |
| 20261228/22 | 21 | 8 | 4.98 | 2.00 | 6.98 | 4.06 | +0.68 | 462 |
| 20261228/23 | 20 | 20 | 5.88 | -2.48 | 3.40 | 0.06 | -6.57 | 445 |
| 20261229/00 | 20 | 10 | 1.66 | 1.13 | 2.79 | 1.67 | +0.02 | 613 |
| 20261229/00 | 18 | 1 | 0.88 | -2.88 | -2.00 | -2.58 | -3.00 | 608 |
| 20261229/01 | 18 | 6 | 1.57 | -12.65 | -11.08 | -12.08 | -2.45 | 449 |
| 20261229/02 | 20 | 19 | 2.66 | 3.70 | 6.36 | 4.62 | -0.19 | 388 |
| 20261229/03 | 20 | 1 | 1.55 | 3.76 | 5.30 | 4.36 | +1.50 | 456 |
| 20261229/04 | 22 | 18 | 15.32 | 5.03 | 20.35 | 11.43 | -0.68 | 463 |
| 20261229/05 | 22 | 3 | 5.67 | -1.65 | 4.02 | 0.38 | +0.85 | 468 |
| 20261229/05 | 23 | 0 | 0.20 | -0.01 | 0.19 | 0.08 | +nan | 468 |
| 20261229/06 | 23 | 2 | 3.87 | 2.11 | 5.98 | 3.55 | -1.41 | 455 |
| 20261229/07 | 23 | 28 | 5.85 | 6.46 | 12.31 | 8.54 | -0.06 | 515 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.62 | -32.00 | -29.38 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.94 | -30.40 | -26.46 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.38 | -28.28 | -24.90 |
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 7.21 | -28.65 | -21.44 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.37 | -34.76 | -20.39 |
| Will Trump veto the chip export bill? | 14.94 | -34.37 | -19.44 |
| US strike on Cuba by December 31? | 6.13 | -25.48 | -19.35 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 15.24 | 10.58 | 25.82 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 11.82 | 14.11 | 25.92 |
| US x Cuba military clash in 2026? | 8.02 | 19.60 | 27.62 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.90 | 13.52 | 31.42 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| O/U 7.5 Rounds | 26.34 | 17.40 | 43.74 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.64 | 16.15 | 49.79 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.02 | 39.37 | 60.39 |