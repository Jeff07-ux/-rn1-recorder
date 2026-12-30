# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 242 (208.2 h of data).
- **Reward:** $1,028.90 (pessimistic $427.04, optimistic $1,426.84).
- **Fill PnL** (marked to mid): $-587.82 on 2,370 fills, $46,036 traded.
- **Net:** $441.08, pessimistic $-160.79. That is about $51 per day (pessimistic $-19).
- **Hours with a positive net:** 144 of 242.

- **Open inventory now:** $326.75 across 18 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $430.13, pessimistic $-171.74. Inventory at liquidation $315.80 against $326.75 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +44.11% (pessimistic -16.08%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $115.75 (pessimistic $44.83, optimistic $169.47).
- **Fill PnL** (marked to mid): $-70.52 on 180 fills, $3,871 traded.
- **Net:** $45.23, pessimistic $-25.68. That is about $53 per day (pessimistic $-30).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/01 | 20 | 10 | 4.36 | 10.32 | 14.67 | 11.97 | +1.08 | 156 |
| 20261228/02 | 22 | 3 | 0.75 | -1.17 | -0.41 | -0.85 | -1.34 | 246 |
| 20261228/08 | 19 | 36 | 7.55 | 12.28 | 19.83 | 14.75 | -0.26 | 299 |
| 20261228/09 | 20 | 10 | 6.89 | -8.50 | -1.61 | -5.26 | -0.12 | 266 |
| 20261228/10 | 20 | 22 | 7.21 | 4.37 | 11.58 | 6.95 | -0.51 | 372 |
| 20261228/11 | 20 | 24 | 17.50 | -6.49 | 11.01 | 0.23 | -0.16 | 328 |
| 20261228/12 | 20 | 31 | 11.58 | 19.58 | 31.16 | 24.37 | -0.14 | 329 |
| 20261228/13 | 21 | 22 | 2.61 | 4.25 | 6.85 | 5.14 | -0.30 | 386 |
| 20261228/13 | 22 | 3 | 0.36 | 0.88 | 1.24 | 1.01 | +0.04 | 485 |
| 20261228/14 | 23 | 7 | 1.89 | 5.96 | 7.85 | 6.74 | +0.65 | 452 |
| 20261228/15 | 24 | 23 | 1.83 | 19.61 | 21.44 | 20.26 | -0.38 | 394 |
| 20261228/16 | 25 | 19 | 3.33 | -10.93 | -7.60 | -9.51 | -3.42 | 489 |
| 20261228/17 | 24 | 26 | 6.30 | -4.84 | 1.46 | -2.46 | -1.82 | 496 |
| 20261228/18 | 26 | 5 | 6.11 | -3.27 | 2.84 | -0.83 | -2.52 | 489 |
| 20261228/19 | 24 | 1 | 1.08 | 1.14 | 2.22 | 1.58 | -2.50 | 513 |
| 20261228/19 | 23 | 4 | 7.22 | 2.85 | 10.07 | 6.16 | -2.16 | 427 |
| 20261228/20 | 21 | 7 | 5.47 | -1.48 | 3.99 | 0.78 | +0.43 | 562 |
| 20261228/21 | 22 | 7 | 4.00 | -5.74 | -1.74 | -4.23 | -2.26 | 403 |
| 20261228/22 | 18 | 5 | 7.38 | -1.49 | 5.89 | 1.75 | -0.46 | 429 |
| 20261228/23 | 18 | 11 | 7.39 | -0.99 | 6.40 | 2.25 | -1.59 | 542 |
| 20261229/00 | 18 | 7 | 3.12 | 0.93 | 4.05 | 2.02 | +0.53 | 604 |
| 20261229/00 | 18 | 1 | 1.23 | 1.78 | 3.01 | 2.20 | -0.00 | 596 |
| 20261229/01 | 18 | 7 | 6.88 | -14.50 | -7.62 | -11.70 | -1.25 | 436 |
| 20261229/02 | 18 | 14 | 4.70 | 2.09 | 6.79 | 3.94 | +0.47 | 379 |
| 20261229/03 | 18 | 2 | 3.52 | 3.09 | 6.62 | 4.46 | +0.25 | 423 |
| 20261229/04 | 21 | 43 | 32.35 | -3.84 | 28.51 | 9.72 | -0.34 | 467 |
| 20261229/05 | 21 | 9 | 9.09 | -1.93 | 7.16 | 1.45 | +0.07 | 571 |
| 20261229/05 | 22 | 0 | 0.19 | 0.08 | 0.27 | 0.15 | +nan | 572 |
| 20261229/06 | 22 | 15 | 4.60 | 0.80 | 5.40 | 2.52 | -2.10 | 533 |
| 20261229/07 | 22 | 21 | 9.37 | -1.41 | 7.96 | 1.89 | -0.17 | 311 |
| 20261229/08 | 23 | 3 | 6.61 | -7.70 | -1.09 | -5.24 | -1.70 | 306 |
| 20261229/09 | 23 | 7 | 3.02 | -4.82 | -1.80 | -3.63 | -2.12 | 360 |
| 20261229/10 | 25 | 4 | 3.96 | -6.32 | -2.36 | -4.75 | -1.00 | 477 |
| 20261229/11 | 24 | 4 | 1.33 | -2.46 | -1.13 | -2.10 | -0.25 | 415 |
| 20261229/18 | 15 | 11 | 1.19 | -0.53 | 0.66 | -0.12 | +0.56 | 585 |
| 20261229/19 | 18 | 2 | 2.53 | -10.08 | -7.55 | -9.15 | -0.06 | 302 |
| 20261229/20 | 21 | 4 | 4.37 | -7.89 | -3.52 | -6.16 | +0.07 | 242 |
| 20261229/21 | 22 | 2 | 2.67 | -3.61 | -0.93 | -2.53 | -4.00 | 263 |
| 20261229/22 | 20 | 5 | 3.50 | 1.28 | 4.78 | 2.57 | +0.06 | 279 |
| 20261229/23 | 22 | 4 | 2.06 | -3.20 | -1.14 | -2.34 | +0.11 | 286 |
| 20261229/23 | 22 | 1 | 1.65 | -2.07 | -0.43 | -1.55 | +0.50 | 296 |
| 20261230/00 | 22 | 2 | 3.55 | -17.84 | -14.30 | -16.36 | -3.50 | 265 |
| 20261230/01 | 22 | 12 | 3.73 | -4.80 | -1.06 | -3.44 | -0.61 | 357 |
| 20261230/02 | 20 | 6 | 2.54 | -1.22 | 1.32 | -0.38 | -0.84 | 394 |
| 20261230/03 | 21 | 9 | 4.63 | 0.79 | 5.43 | 2.58 | -0.39 | 346 |
| 20261230/04 | 22 | 7 | 4.60 | 8.59 | 13.19 | 10.39 | -2.25 | 320 |
| 20261230/04 | 22 | 0 | 0.17 | 0.00 | 0.17 | 0.07 | +nan | 320 |
| 20261230/05 | 22 | 7 | 4.53 | -5.43 | -0.90 | -3.72 | -1.67 | 327 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.95 | -32.00 | -30.05 |
| Will Doumbe win by KO/TKO/DQ? | 11.95 | -32.71 | -20.76 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.45 | -28.28 | -19.83 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 4.10 | -23.92 | -19.82 |
| Will Trump veto the chip export bill? | 11.25 | -30.74 | -19.49 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.22 | -28.65 | -19.43 |
| Will Spider-Man die in Avengers: Doomsday? | 14.76 | -32.27 | -17.52 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 9.39 | -21.84 | -12.45 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 17.21 | 14.85 | 32.07 |
| US strike on Cuba by December 31? | 31.38 | 4.46 | 35.84 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 23.79 | 17.01 | 40.80 |
| Will Jake Paul win by decision? | 6.91 | 44.96 | 51.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.49 | 19.07 | 52.57 |
| O/U 7.5 Rounds | 27.01 | 26.71 | 53.72 |
| Will 4 Jensen Huang affairs be reported by December 31? | 25.74 | 28.17 | 53.91 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 51.57 | 9.91 | 61.48 |