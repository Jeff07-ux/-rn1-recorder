# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 176 (152.1 h of data).
- **Reward:** $626.62 (pessimistic $264.86, optimistic $875.45).
- **Fill PnL** (marked to mid): $-404.56 on 1,627 fills, $30,220 traded.
- **Net:** $222.06, pessimistic $-139.70. That is about $35 per day (pessimistic $-22).
- **Hours with a positive net:** 103 of 176.

- **Open inventory now:** $326.06 across 25 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $208.55, pessimistic $-153.21. Inventory at liquidation $312.55 against $326.06 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +22.21% (pessimistic -13.97%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 26 markets with about $2,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $110.44 (pessimistic $48.83, optimistic $132.94).
- **Fill PnL** (marked to mid): $68.32 on 373 fills, $6,334 traded.
- **Net:** $178.76, pessimistic $117.15. That is about $207 per day (pessimistic $136).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261226/13 | 21 | 23 | 2.68 | -1.02 | 1.66 | 0.11 | -2.67 | 300 |
| 20261226/14 | 24 | 14 | 3.23 | 9.02 | 12.24 | 10.46 | +1.15 | 260 |
| 20261226/15 | 23 | 0 | 0.42 | -6.47 | -6.04 | -6.30 | +nan | 254 |
| 20261226/15 | 23 | 3 | 2.79 | -0.18 | 2.61 | 0.97 | -0.60 | 277 |
| 20261226/16 | 24 | 14 | 2.17 | 9.90 | 12.06 | 10.83 | -1.72 | 383 |
| 20261226/17 | 25 | 19 | 3.40 | 7.38 | 10.78 | 8.83 | -0.16 | 491 |
| 20261226/18 | 22 | 9 | 2.37 | -12.95 | -10.58 | -11.88 | -0.20 | 529 |
| 20261226/19 | 21 | 24 | 2.66 | 9.28 | 11.94 | 10.38 | +0.12 | 204 |
| 20261226/20 | 23 | 2 | 1.15 | -0.07 | 1.08 | 0.41 | +0.25 | 247 |
| 20261226/23 | 25 | 8 | 1.38 | 0.94 | 2.32 | 1.50 | +0.30 | 329 |
| 20261227/00 | 24 | 12 | 1.98 | -0.92 | 1.06 | -0.21 | -2.39 | 332 |
| 20261227/01 | 24 | 1 | 2.31 | 5.30 | 7.61 | 5.89 | +0.50 | 341 |
| 20261227/02 | 25 | 5 | 1.93 | -3.40 | -1.46 | -2.50 | -0.89 | 276 |
| 20261227/03 | 25 | 12 | 2.96 | 3.82 | 6.77 | 4.97 | -0.94 | 280 |
| 20261227/04 | 24 | 3 | 1.89 | -1.59 | 0.31 | -1.07 | +0.50 | 267 |
| 20261227/04 | 25 | 1 | 1.04 | 1.07 | 2.11 | 1.48 | +0.50 | 265 |
| 20261227/05 | 24 | 7 | 2.24 | -2.02 | 0.23 | -1.16 | -0.06 | 211 |
| 20261227/06 | 25 | 2 | 2.16 | -2.93 | -0.78 | -2.25 | -1.38 | 191 |
| 20261227/07 | 25 | 2 | 2.09 | 1.46 | 3.54 | 2.39 | +1.77 | 215 |
| 20261227/08 | 25 | 5 | 3.57 | -1.48 | 2.08 | 0.21 | -0.75 | 255 |
| 20261227/09 | 24 | 7 | 2.26 | 8.14 | 10.41 | 9.08 | -0.43 | 312 |
| 20261227/09 | 23 | 0 | 0.08 | 0.00 | 0.08 | 0.04 | +nan | 312 |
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
| Will Sheikh Hasina return to Bangladesh by December 31? | 11.23 | 16.03 | 27.27 |
| US x Cuba military clash in 2026? | 7.92 | 19.60 | 27.53 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| O/U 7.5 Rounds | 26.34 | 17.40 | 43.74 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 41.87 | 4.66 | 46.52 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 32.13 | 16.05 | 48.17 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 23.92 | 33.08 | 57.00 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.77 | 46.78 | 66.55 |