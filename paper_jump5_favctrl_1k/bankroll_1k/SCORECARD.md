# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 307 (264.4 h of data).
- **Reward:** $1,524.28 (pessimistic $626.17, optimistic $2,118.17).
- **Fill PnL** (marked to mid): $-956.74 on 4,664 fills, $96,062 traded.
- **Net:** $567.54, pessimistic $-330.57. That is about $52 per day (pessimistic $-30).
- **Hours with a positive net:** 185 of 307.

- **Open inventory now:** $267.46 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $552.56, pessimistic $-345.55. Inventory at liquidation $252.48 against $267.46 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +56.75% (pessimistic -33.06%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $205.93 (pessimistic $80.08, optimistic $304.05).
- **Fill PnL** (marked to mid): $-181.04 on 1,092 fills, $26,261 traded.
- **Net:** $24.89, pessimistic $-100.96. That is about $29 per day (pessimistic $-119).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/09 | 27 | 25 | 6.00 | 30.22 | 36.22 | 32.42 | -0.34 | 460 |
| 20261231/10 | 27 | 49 | 4.15 | -19.44 | -15.29 | -18.07 | -0.78 | 223 |
| 20261231/11 | 28 | 14 | 6.71 | 2.68 | 9.40 | 5.42 | -0.32 | 311 |
| 20261231/12 | 27 | 57 | 4.94 | 11.22 | 16.17 | 13.12 | -0.11 | 234 |
| 20261231/13 | 30 | 15 | 4.99 | 9.67 | 14.66 | 11.47 | -0.88 | 292 |
| 20261231/14 | 29 | 3 | 4.64 | 8.63 | 13.27 | 10.26 | -2.75 | 215 |
| 20261231/15 | 31 | 23 | 4.25 | 9.65 | 13.89 | 11.22 | +0.15 | 328 |
| 20261231/16 | 31 | 5 | 2.15 | -10.69 | -8.53 | -9.90 | -0.17 | 261 |
| 20261231/16 | 31 | 14 | 3.01 | 3.92 | 6.94 | 5.07 | +0.43 | 422 |
| 20261231/17 | 29 | 47 | 7.82 | 16.94 | 24.76 | 20.51 | +0.67 | 477 |
| 20261231/18 | 29 | 36 | 8.26 | 17.96 | 26.22 | 21.99 | +0.04 | 350 |
| 20261231/19 | 27 | 48 | 14.76 | -0.20 | 14.56 | 4.94 | -0.91 | 402 |
| 20261231/20 | 24 | 27 | 13.06 | -71.44 | -58.38 | -66.72 | -0.89 | 413 |
| 20261231/21 | 25 | 27 | 14.56 | -16.81 | -2.25 | -11.51 | +0.43 | 446 |
| 20261231/21 | 23 | 8 | 1.72 | -13.08 | -11.36 | -12.49 | -0.05 | 514 |
| 20261231/22 | 24 | 100 | 13.88 | 10.33 | 24.21 | 15.56 | +0.54 | 361 |
| 20261231/23 | 26 | 120 | 34.55 | 22.66 | 57.21 | 37.36 | +0.70 | 316 |
| 20270101/00 | 27 | 26 | 13.68 | -23.87 | -10.18 | -18.76 | -0.80 | 352 |
| 20270101/01 | 28 | 50 | 19.75 | 10.74 | 30.49 | 18.62 | -0.23 | 309 |
| 20270101/02 | 28 | 18 | 6.30 | -53.65 | -47.35 | -51.48 | -2.17 | 336 |
| 20270101/03 | 27 | 4 | 3.56 | -6.76 | -3.20 | -5.45 | -2.00 | 461 |
| 20270101/09 | 26 | 7 | 1.05 | 1.00 | 2.05 | 1.34 | -0.57 | 485 |
| 20270101/10 | 24 | 46 | 8.05 | -10.49 | -2.44 | -7.54 | -0.62 | 433 |
| 20270101/11 | 25 | 13 | 6.39 | 10.10 | 16.49 | 12.04 | -0.20 | 300 |
| 20270101/12 | 28 | 10 | 4.26 | -4.34 | -0.08 | -2.75 | +0.20 | 415 |
| 20270101/13 | 27 | 13 | 6.36 | 0.35 | 6.71 | 2.46 | -1.14 | 434 |
| 20270101/14 | 26 | 31 | 10.06 | -2.58 | 7.48 | 1.30 | +0.27 | 413 |
| 20270101/15 | 25 | 10 | 6.33 | 4.52 | 10.85 | 6.85 | +0.52 | 454 |
| 20270101/15 | 26 | 28 | 8.58 | -2.28 | 6.30 | 1.12 | -0.69 | 330 |
| 20270101/16 | 27 | 30 | 18.19 | 9.55 | 27.74 | 16.41 | +0.22 | 404 |
| 20270101/17 | 28 | 49 | 21.37 | 15.26 | 36.63 | 24.19 | +0.13 | 366 |
| 20270101/18 | 28 | 104 | 21.55 | -1.37 | 20.18 | 7.30 | +0.14 | 284 |
| 20270101/19 | 29 | 62 | 15.85 | -18.76 | -2.91 | -12.60 | -0.53 | 359 |
| 20270101/20 | 28 | 109 | 11.96 | -22.86 | -10.90 | -18.43 | +0.27 | 448 |
| 20270101/20 | 29 | 78 | 5.42 | -15.67 | -10.24 | -13.68 | -0.14 | 306 |
| 20270101/21 | 29 | 180 | 13.55 | 117.36 | 130.91 | 122.31 | -0.04 | 377 |
| 20270101/22 | 28 | 275 | 14.81 | -166.52 | -151.71 | -160.92 | -0.12 | 322 |
| 20270101/23 | 16 | 16 | 12.72 | -50.48 | -37.76 | -45.73 | -1.29 | 449 |
| 20270102/00 | 18 | 20 | 5.15 | -17.07 | -11.92 | -14.98 | -1.63 | 364 |
| 20270102/01 | 17 | 9 | 4.88 | -30.68 | -25.79 | -28.50 | -2.04 | 270 |
| 20270102/02 | 20 | 2 | 0.59 | 21.09 | 21.68 | 21.33 | +2.70 | 308 |
| 20270102/02 | 19 | 8 | 2.23 | -15.67 | -13.43 | -14.75 | -0.57 | 293 |
| 20270102/03 | 22 | 11 | 3.24 | -24.33 | -21.10 | -23.07 | -1.14 | 343 |
| 20270102/04 | 21 | 7 | 3.72 | 16.60 | 20.32 | 18.18 | -0.42 | 261 |
| 20270102/05 | 22 | 10 | 4.83 | -11.79 | -6.96 | -9.66 | -0.15 | 438 |
| 20270102/06 | 22 | 24 | 4.96 | 10.54 | 15.50 | 12.64 | -0.01 | 427 |
| 20270102/07 | 20 | 5 | 2.50 | 6.98 | 9.48 | 7.97 | -0.55 | 302 |
| 20270102/07 | 22 | 1 | 2.79 | 1.13 | 3.92 | 2.04 | -1.50 | 267 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Ornn H200 Index be between $4.50 and $5.00 on December 31, 2026? | 7.11 | -47.91 | -40.80 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.33 | -32.00 | -28.67 |
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.25 | -28.40 | -24.15 |
| Next Grok Model (4.8+) released by January 7, 2027? | 8.25 | -32.38 | -24.13 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.27 | -28.28 | -24.01 |
| Israel x Iran ceasefire continues through January 15, 2027? | 19.84 | -40.93 | -21.09 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.80 | -28.65 | -19.85 |
| US x Cuba military clash in 2026? | 9.58 | 24.42 | 34.00 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 34.93 | -0.31 | 34.62 |
| O/U 7.5 Rounds | 25.72 | 17.75 | 43.47 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 21.30 | 25.45 | 46.75 |
| Will Magnus Carlsen win the 2026 FIDE World Rapid Open Championship? | 7.57 | 40.83 | 48.40 |
| Israel x Iran ceasefire continues through January 1, 2027? | 27.85 | 41.73 | 69.59 |
| Israel x Iran ceasefire continues through January 2, 2027? | 50.49 | 46.86 | 97.35 |
| Israel x Iran ceasefire continues through January 31, 2027? | 28.97 | 92.78 | 121.76 |