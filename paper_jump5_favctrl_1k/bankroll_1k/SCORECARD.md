# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 215 (185.6 h of data).
- **Reward:** $954.50 (pessimistic $403.33, optimistic $1,320.15).
- **Fill PnL** (marked to mid): $-568.38 on 2,387 fills, $43,734 traded.
- **Net:** $386.12, pessimistic $-165.05. That is about $50 per day (pessimistic $-21).
- **Hours with a positive net:** 132 of 215.

- **Open inventory now:** $349.62 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $377.78, pessimistic $-173.39. Inventory at liquidation $341.28 against $349.62 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +38.61% (pessimistic -16.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 26 markets with about $2,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $121.54 (pessimistic $47.97, optimistic $172.80).
- **Fill PnL** (marked to mid): $-8.52 on 243 fills, $4,170 traded.
- **Net:** $113.02, pessimistic $39.45. That is about $132 per day (pessimistic $46).
- **Hours with a positive net:** 20 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/11 | 24 | 43 | 3.83 | 25.74 | 29.57 | 27.44 | +0.88 | 357 |
| 20261227/12 | 24 | 28 | 13.03 | 7.59 | 20.62 | 14.27 | +0.03 | 371 |
| 20261227/13 | 27 | 39 | 8.42 | -1.56 | 6.85 | 1.32 | +0.67 | 352 |
| 20261227/14 | 26 | 74 | 16.22 | 23.81 | 40.03 | 32.35 | -0.23 | 367 |
| 20261227/15 | 26 | 44 | 4.76 | 4.88 | 9.64 | 7.13 | +0.07 | 438 |
| 20261227/15 | 25 | 61 | 5.12 | -34.41 | -29.28 | -32.13 | +0.19 | 259 |
| 20261227/16 | 27 | 34 | 13.80 | -15.83 | -2.03 | -8.59 | +1.02 | 344 |
| 20261227/17 | 27 | 48 | 14.49 | 26.06 | 40.56 | 33.46 | -0.87 | 295 |
| 20261227/18 | 27 | 65 | 10.80 | -64.13 | -53.33 | -59.20 | +0.58 | 289 |
| 20261227/19 | 27 | 28 | 13.26 | 3.24 | 16.50 | 7.18 | -1.26 | 369 |
| 20261227/20 | 27 | 11 | 2.03 | 4.58 | 6.61 | 5.33 | -1.09 | 380 |
| 20261227/20 | 26 | 2 | 0.71 | 0.64 | 1.35 | 0.93 | +0.79 | 376 |
| 20261227/21 | 28 | 7 | 3.13 | 11.81 | 14.94 | 13.01 | +1.11 | 301 |
| 20261227/22 | 27 | 8 | 3.02 | -4.88 | -1.86 | -3.82 | -2.45 | 396 |
| 20261227/23 | 27 | 17 | 1.98 | 10.48 | 12.46 | 11.27 | -0.68 | 467 |
| 20261228/00 | 25 | 24 | 2.01 | -7.13 | -5.12 | -6.36 | -1.19 | 326 |
| 20261228/01 | 26 | 8 | 4.44 | 16.31 | 20.75 | 18.32 | +1.34 | 316 |
| 20261228/02 | 25 | 2 | 0.73 | 0.68 | 1.41 | 0.99 | -1.25 | 352 |
| 20261228/08 | 21 | 32 | 6.22 | 1.87 | 8.09 | 4.05 | -0.43 | 397 |
| 20261228/09 | 23 | 37 | 4.44 | -13.13 | -8.69 | -10.84 | -2.42 | 316 |
| 20261228/10 | 23 | 29 | 5.38 | 17.41 | 22.78 | 19.21 | +0.06 | 403 |
| 20261228/11 | 24 | 21 | 13.25 | -15.14 | -1.88 | -10.13 | -0.25 | 515 |
| 20261228/12 | 22 | 32 | 10.96 | 35.61 | 46.57 | 40.44 | -0.61 | 296 |
| 20261228/13 | 25 | 18 | 3.00 | 1.97 | 4.98 | 2.90 | +1.54 | 297 |
| 20261228/13 | 25 | 2 | 1.16 | 13.46 | 14.62 | 14.09 | -4.43 | 288 |
| 20261228/14 | 25 | 30 | 2.51 | 12.97 | 15.48 | 14.05 | -1.68 | 262 |
| 20261228/15 | 26 | 22 | 3.28 | 8.83 | 12.11 | 10.12 | -1.30 | 360 |
| 20261228/16 | 26 | 13 | 2.43 | -6.92 | -4.49 | -5.87 | -4.04 | 416 |
| 20261228/17 | 24 | 18 | 8.22 | -5.77 | 2.44 | -2.41 | -3.34 | 429 |
| 20261228/18 | 26 | 5 | 5.28 | -4.55 | 0.73 | -2.49 | -0.32 | 414 |
| 20261228/19 | 23 | 1 | 0.63 | 7.21 | 7.84 | 7.45 | -2.50 | 401 |
| 20261228/19 | 24 | 15 | 7.45 | -5.50 | 1.95 | -2.33 | -0.60 | 485 |
| 20261228/20 | 22 | 0 | 4.70 | 1.12 | 5.82 | 3.06 | +nan | 486 |
| 20261228/21 | 24 | 9 | 5.66 | -9.34 | -3.68 | -7.10 | -2.32 | 405 |
| 20261228/22 | 21 | 8 | 7.56 | -3.10 | 4.46 | 0.18 | -0.10 | 517 |
| 20261228/23 | 21 | 5 | 5.08 | 0.70 | 5.78 | 2.76 | -3.50 | 529 |
| 20261229/00 | 21 | 7 | 3.16 | 1.01 | 4.17 | 2.17 | +0.53 | 591 |
| 20261229/00 | 21 | 1 | 0.85 | 0.65 | 1.51 | 0.97 | -0.00 | 582 |
| 20261229/01 | 20 | 7 | 3.01 | -12.83 | -9.81 | -11.74 | -2.63 | 520 |
| 20261229/02 | 19 | 16 | 3.66 | 2.50 | 6.17 | 4.06 | +0.05 | 454 |
| 20261229/03 | 21 | 5 | 3.36 | 4.81 | 8.17 | 6.17 | +0.37 | 522 |
| 20261229/04 | 23 | 45 | 21.91 | -1.31 | 20.60 | 7.16 | -0.54 | 519 |
| 20261229/05 | 23 | 5 | 12.46 | -3.78 | 8.68 | 0.96 | +0.49 | 520 |
| 20261229/05 | 24 | 0 | 0.25 | 0.26 | 0.51 | 0.37 | +nan | 521 |
| 20261229/06 | 23 | 5 | 2.98 | -0.98 | 2.00 | -0.26 | +0.05 | 473 |
| 20261229/07 | 23 | 16 | 8.29 | 1.55 | 9.84 | 4.63 | +0.11 | 420 |
| 20261229/08 | 24 | 3 | 5.63 | -4.23 | 1.40 | -1.99 | -0.41 | 334 |
| 20261229/09 | 26 | 5 | 2.00 | -5.28 | -3.27 | -4.58 | +0.08 | 350 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.33 | -32.00 | -28.67 |
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.25 | -28.40 | -24.15 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.27 | -28.28 | -24.01 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.80 | -28.65 | -19.85 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 6.60 | -25.54 | -18.94 |
| Will Trump veto the chip export bill? | 13.63 | -27.03 | -13.40 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.43 | -20.35 | -12.92 |
| Will there be no next Grok model (4.8+) release by December 31, 2026? | 2.60 | 26.59 | 29.19 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 15.09 | 15.94 | 31.02 |
| US x Cuba military clash in 2026? | 9.58 | 24.42 | 34.00 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 34.91 | -0.31 | 34.61 |
| O/U 7.5 Rounds | 25.72 | 17.75 | 43.47 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 21.30 | 25.45 | 46.75 |
| Will 4 Jensen Huang affairs be reported by December 31? | 22.84 | 24.64 | 47.48 |
| Will Magnus Carlsen win the 2026 FIDE World Rapid Open Championship? | 7.57 | 40.83 | 48.40 |