# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 271 (233.6 h of data).
- **Reward:** $1,190.32 (pessimistic $495.13, optimistic $1,641.57).
- **Fill PnL** (marked to mid): $-692.72 on 2,740 fills, $54,289 traded.
- **Net:** $497.60, pessimistic $-197.58. That is about $51 per day (pessimistic $-20).
- **Hours with a positive net:** 160 of 271.

- **Open inventory now:** $442.68 across 20 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $488.54, pessimistic $-206.64. Inventory at liquidation $433.62 against $442.68 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +49.76% (pessimistic -19.76%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $146.07 (pessimistic $62.06, optimistic $193.63).
- **Fill PnL** (marked to mid): $-104.98 on 354 fills, $7,819 traded.
- **Net:** $41.08, pessimistic $-42.92. That is about $47 per day (pessimistic $-49).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261230/06 | 23 | 0 | 3.81 | -1.82 | 1.99 | -0.37 | +nan | 325 |
| 20261230/07 | 23 | 8 | 2.26 | 4.49 | 6.75 | 5.33 | -1.28 | 315 |
| 20261230/08 | 24 | 6 | 4.17 | 3.11 | 7.27 | 4.90 | -0.55 | 218 |
| 20261230/09 | 24 | 2 | 4.17 | -4.35 | -0.19 | -2.73 | -2.00 | 238 |
| 20261230/10 | 24 | 0 | 0.94 | -1.33 | -0.39 | -1.01 | +nan | 236 |
| 20261230/10 | 24 | 4 | 2.15 | -2.06 | 0.09 | -1.21 | +0.03 | 235 |
| 20261230/11 | 25 | 12 | 3.70 | -7.56 | -3.86 | -6.10 | -3.34 | 308 |
| 20261230/12 | 25 | 12 | 3.86 | -1.87 | 1.98 | -0.50 | +0.17 | 385 |
| 20261230/13 | 23 | 5 | 2.13 | -12.77 | -10.63 | -12.04 | -2.86 | 464 |
| 20261230/14 | 23 | 4 | 2.35 | 8.01 | 10.37 | 8.84 | -0.29 | 438 |
| 20261230/15 | 24 | 17 | 3.33 | 9.98 | 13.31 | 11.36 | -0.20 | 524 |
| 20261230/15 | 23 | 0 | 0.20 | -3.23 | -3.03 | -3.16 | +nan | 521 |
| 20261230/16 | 22 | 23 | 4.99 | -23.18 | -18.19 | -20.85 | -1.26 | 473 |
| 20261230/17 | 23 | 25 | 7.10 | -21.21 | -14.11 | -17.84 | -1.59 | 468 |
| 20261230/18 | 21 | 10 | 4.14 | -2.53 | 1.62 | -1.06 | -0.21 | 476 |
| 20261230/19 | 21 | 3 | 4.02 | 1.22 | 5.24 | 2.82 | +2.35 | 519 |
| 20261230/20 | 21 | 6 | 2.92 | -15.64 | -12.72 | -14.58 | -3.14 | 498 |
| 20261230/21 | 21 | 2 | 1.41 | 0.59 | 2.01 | 1.22 | -0.67 | 541 |
| 20261231/00 | 18 | 35 | 1.25 | -2.84 | -1.59 | -2.41 | +1.33 | 539 |
| 20261231/01 | 19 | 6 | 3.54 | -14.39 | -10.85 | -12.90 | -0.16 | 252 |
| 20261231/02 | 22 | 14 | 3.56 | 2.67 | 6.24 | 4.02 | +0.59 | 250 |
| 20261231/03 | 21 | 8 | 6.98 | 9.78 | 16.76 | 11.72 | -0.18 | 342 |
| 20261231/04 | 22 | 16 | 13.77 | 29.18 | 42.96 | 34.66 | -0.03 | 340 |
| 20261231/05 | 19 | 53 | 16.13 | -30.39 | -14.26 | -21.48 | -0.49 | 450 |
| 20261231/05 | 23 | 6 | 7.85 | 0.82 | 8.67 | 3.87 | -3.39 | 478 |
| 20261231/06 | 20 | 22 | 26.48 | 15.18 | 41.66 | 28.09 | -1.05 | 430 |
| 20261231/07 | 18 | 18 | 13.54 | -34.36 | -20.81 | -28.79 | -0.45 | 425 |
| 20261231/08 | 20 | 16 | 3.96 | -0.12 | 3.84 | 1.28 | -0.23 | 506 |
| 20261231/09 | 20 | 37 | 6.68 | -10.28 | -3.59 | -7.89 | -0.36 | 443 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.95 | -32.00 | -30.05 |
| Will Doumbe win by KO/TKO/DQ? | 11.95 | -32.71 | -20.76 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.45 | -28.28 | -19.83 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 4.10 | -23.92 | -19.82 |
| Will Trump veto the chip export bill? | 11.25 | -30.74 | -19.49 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.22 | -28.65 | -19.43 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.70 | -20.00 | -19.30 |
| Will Spider-Man die in Avengers: Doomsday? | 14.76 | -32.27 | -17.52 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 17.48 | 16.80 | 34.29 |
| US strike on Cuba by December 31? | 31.38 | 4.46 | 35.84 |
| US x Cuba effective ceasefire continues through February 28, 2027? | 15.60 | 20.62 | 36.22 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 23.79 | 17.01 | 40.80 |
| Will Jake Paul win by decision? | 6.91 | 44.96 | 51.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.49 | 19.07 | 52.57 |
| O/U 7.5 Rounds | 27.01 | 26.71 | 53.72 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 51.57 | 9.91 | 61.48 |