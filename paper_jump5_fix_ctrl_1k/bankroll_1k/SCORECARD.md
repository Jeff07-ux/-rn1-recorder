# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 268 (231.5 h of data).
- **Reward:** $1,132.67 (pessimistic $470.06, optimistic $1,582.54).
- **Fill PnL** (marked to mid): $-575.74 on 2,828 fills, $55,269 traded.
- **Net:** $556.93, pessimistic $-105.68. That is about $58 per day (pessimistic $-11).
- **Hours with a positive net:** 166 of 268.

- **Open inventory now:** $263.97 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $550.30, pessimistic $-112.31. Inventory at liquidation $257.34 against $263.97 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +55.69% (pessimistic -10.57%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 26 markets with about $2,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $133.86 (pessimistic $55.44, optimistic $179.10).
- **Fill PnL** (marked to mid): $-93.59 on 360 fills, $7,928 traded.
- **Net:** $40.27, pessimistic $-38.15. That is about $45 per day (pessimistic $-43).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/11 | 25 | 2 | 1.04 | -3.71 | -2.67 | -3.33 | -0.92 | 441 |
| 20261229/18 | 17 | 13 | 1.19 | 0.30 | 1.49 | 0.70 | +0.73 | 417 |
| 20261229/19 | 21 | 2 | 2.17 | -2.00 | 0.17 | -1.20 | +0.25 | 298 |
| 20261229/20 | 24 | 8 | 4.27 | -2.93 | 1.34 | -1.33 | -0.51 | 215 |
| 20261229/21 | 24 | 6 | 2.79 | -4.35 | -1.57 | -3.26 | -1.67 | 235 |
| 20261229/22 | 22 | 6 | 3.94 | 1.50 | 5.45 | 3.01 | +0.17 | 253 |
| 20261229/23 | 24 | 4 | 1.77 | -1.13 | 0.64 | -0.42 | +0.13 | 348 |
| 20261229/23 | 23 | 2 | 1.33 | 0.64 | 1.97 | 1.11 | +0.75 | 316 |
| 20261230/00 | 22 | 3 | 3.30 | -16.65 | -13.35 | -15.25 | -2.98 | 311 |
| 20261230/01 | 22 | 19 | 4.10 | -14.14 | -10.05 | -12.63 | -0.71 | 484 |
| 20261230/02 | 21 | 10 | 2.41 | 6.45 | 8.86 | 7.27 | -0.63 | 337 |
| 20261230/03 | 21 | 7 | 5.01 | 0.77 | 5.78 | 2.72 | -0.37 | 383 |
| 20261230/04 | 22 | 10 | 4.93 | 9.27 | 14.21 | 11.23 | -1.21 | 441 |
| 20261230/04 | 22 | 0 | 0.20 | 1.74 | 1.94 | 1.82 | +nan | 442 |
| 20261230/05 | 21 | 5 | 3.82 | -3.30 | 0.52 | -1.86 | -1.50 | 434 |
| 20261230/06 | 22 | 0 | 2.89 | -0.44 | 2.45 | 0.71 | +nan | 433 |
| 20261230/07 | 23 | 7 | 3.61 | 4.04 | 7.65 | 5.10 | -1.70 | 326 |
| 20261230/08 | 24 | 8 | 2.92 | 4.52 | 7.44 | 5.49 | -0.45 | 324 |
| 20261230/09 | 23 | 0 | 4.17 | -4.91 | -0.75 | -3.24 | +nan | 319 |
| 20261230/10 | 22 | 0 | 0.86 | 0.14 | 1.00 | 0.42 | +nan | 319 |
| 20261230/10 | 22 | 0 | 1.52 | -2.98 | -1.47 | -2.49 | +nan | 316 |
| 20261230/11 | 23 | 3 | 2.63 | -13.94 | -11.31 | -12.94 | -4.33 | 260 |
| 20261230/12 | 23 | 8 | 3.44 | 0.30 | 3.74 | 1.44 | +0.63 | 318 |
| 20261230/13 | 20 | 9 | 2.40 | -6.17 | -3.77 | -5.30 | -2.58 | 377 |
| 20261230/14 | 20 | 5 | 3.16 | 10.20 | 13.36 | 11.46 | -0.02 | 404 |
| 20261230/15 | 22 | 19 | 2.37 | 9.69 | 12.06 | 10.66 | -0.41 | 430 |
| 20261230/15 | 21 | 0 | 0.27 | -2.56 | -2.28 | -2.47 | +nan | 428 |
| 20261230/16 | 20 | 10 | 3.23 | 11.82 | 15.05 | 13.18 | -2.98 | 433 |
| 20261230/17 | 20 | 18 | 3.67 | -5.84 | -2.17 | -4.36 | -0.72 | 402 |
| 20261230/18 | 19 | 4 | 4.53 | 6.86 | 11.39 | 8.91 | +0.38 | 322 |
| 20261230/19 | 20 | 5 | 3.91 | -1.48 | 2.43 | 0.22 | -3.89 | 331 |
| 20261230/20 | 21 | 15 | 4.38 | -24.62 | -20.24 | -22.71 | -1.30 | 525 |
| 20261230/21 | 20 | 7 | 1.43 | 6.18 | 7.61 | 6.82 | -0.55 | 390 |
| 20261231/00 | 18 | 43 | 1.71 | -26.15 | -24.44 | -25.56 | +0.10 | 393 |
| 20261231/01 | 21 | 8 | 4.09 | -15.32 | -11.23 | -13.63 | -0.67 | 243 |
| 20261231/02 | 22 | 13 | 5.37 | -2.38 | 2.98 | -0.03 | +0.18 | 305 |
| 20261231/03 | 20 | 9 | 6.91 | 1.26 | 8.16 | 3.17 | +0.73 | 426 |
| 20261231/04 | 21 | 28 | 7.45 | 4.04 | 11.48 | 6.59 | -0.47 | 291 |
| 20261231/05 | 23 | 25 | 11.52 | -6.90 | 4.62 | -1.38 | -0.47 | 356 |
| 20261231/05 | 23 | 4 | 9.69 | -15.45 | -5.76 | -11.02 | -2.71 | 468 |
| 20261231/06 | 22 | 27 | 21.99 | 16.93 | 38.92 | 27.13 | -0.61 | 267 |
| 20261231/07 | 22 | 11 | 13.11 | -33.88 | -20.77 | -28.46 | -3.90 | 346 |
| 20261231/08 | 23 | 10 | 2.81 | -11.52 | -8.71 | -10.52 | -0.26 | 351 |
| 20261231/09 | 24 | 25 | 5.67 | 9.90 | 15.57 | 11.83 | +0.72 | 281 |
| 20261231/10 | 23 | 23 | 7.32 | -4.65 | 2.67 | -1.94 | -1.14 | 346 |
| 20261231/11 | 0 | 0 | 0.00 | -0.24 | -0.24 | -0.24 | +nan | 315 |
| 20261231/11 | 26 | 19 | 5.77 | -7.54 | -1.77 | -5.32 | -1.48 | 384 |
| 20261231/12 | 26 | 32 | 3.51 | -11.92 | -8.42 | -10.48 | -0.70 | 264 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Doumbe win by KO/TKO/DQ? | 13.49 | -53.39 | -39.90 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.37 | -39.79 | -33.42 |
| US x Iran effective ceasefire continues through January 31, 2027? | 0.27 | -27.78 | -27.51 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 22.89 | -47.57 | -24.69 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.80 | -23.50 | -20.70 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.97 | -23.94 | -19.98 |
| Will Trump veto the chip export bill? | 14.77 | -32.34 | -17.57 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 22.23 | -38.24 | -16.01 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 23.70 | 7.14 | 30.84 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 36.24 | 1.17 | 37.42 |
| Will 4 Jensen Huang affairs be reported by December 31? | 29.07 | 9.84 | 38.91 |
| Will Jake Paul win by decision? | 6.67 | 35.69 | 42.37 |
| O/U 7.5 Rounds | 27.83 | 17.40 | 45.23 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.46 | 44.16 | 63.61 |
| Israel x Iran ceasefire continues through January 31, 2027? | 7.16 | 58.08 | 65.25 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |