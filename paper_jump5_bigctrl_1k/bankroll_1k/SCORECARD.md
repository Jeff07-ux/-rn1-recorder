# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 187 (161.3 h of data).
- **Reward:** $801.65 (pessimistic $338.87, optimistic $1,105.59).
- **Fill PnL** (marked to mid): $-588.20 on 2,040 fills, $39,548 traded.
- **Net:** $213.45, pessimistic $-249.33. That is about $32 per day (pessimistic $-37).
- **Hours with a positive net:** 105 of 187.

- **Open inventory now:** $423.04 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $203.77, pessimistic $-259.01. Inventory at liquidation $413.36 against $423.04 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +21.34% (pessimistic -24.93%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $166.51 (pessimistic $68.60, optimistic $191.18).
- **Fill PnL** (marked to mid): $38.44 on 622 fills, $11,036 traded.
- **Net:** $204.95, pessimistic $107.03. That is about $243 per day (pessimistic $127).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/09 | 20 | 7 | 1.02 | 1.88 | 2.90 | 2.26 | +0.47 | 426 |
| 20261226/10 | 19 | 13 | 2.56 | -16.65 | -14.09 | -15.55 | -1.53 | 487 |
| 20261226/11 | 20 | 4 | 2.49 | 11.77 | 14.26 | 12.69 | +0.64 | 418 |
| 20261226/12 | 21 | 7 | 1.96 | -6.18 | -4.22 | -5.44 | -0.85 | 435 |
| 20261226/13 | 21 | 53 | 4.18 | 9.79 | 13.97 | 11.63 | -1.29 | 305 |
| 20261226/14 | 20 | 15 | 4.19 | 4.04 | 8.23 | 5.79 | +0.64 | 310 |
| 20261226/15 | 20 | 0 | 0.81 | -6.83 | -6.01 | -6.54 | +nan | 303 |
| 20261226/15 | 19 | 2 | 3.07 | -3.18 | -0.11 | -1.94 | -1.44 | 286 |
| 20261226/16 | 23 | 15 | 3.53 | 13.41 | 16.95 | 14.78 | -1.76 | 408 |
| 20261226/17 | 23 | 25 | 4.82 | 8.98 | 13.80 | 11.06 | -0.39 | 432 |
| 20261226/18 | 23 | 7 | 2.61 | -0.13 | 2.47 | 0.88 | -0.18 | 461 |
| 20261226/19 | 22 | 18 | 4.00 | 9.42 | 13.42 | 11.39 | +0.12 | 373 |
| 20261226/20 | 23 | 3 | 1.43 | -2.55 | -1.12 | -1.98 | +0.46 | 455 |
| 20261226/23 | 24 | 4 | 1.20 | -8.22 | -7.02 | -7.74 | -0.01 | 499 |
| 20261227/00 | 25 | 13 | 2.61 | -1.41 | 1.19 | -0.50 | -1.76 | 354 |
| 20261227/01 | 24 | 1 | 2.81 | -2.98 | -0.17 | -2.24 | -0.45 | 384 |
| 20261227/02 | 25 | 8 | 2.40 | 5.28 | 7.68 | 6.37 | +0.23 | 310 |
| 20261227/03 | 21 | 5 | 3.11 | 1.30 | 4.41 | 2.36 | +0.04 | 322 |
| 20261227/04 | 22 | 0 | 1.02 | -1.97 | -0.95 | -1.57 | +nan | 282 |
| 20261227/04 | 22 | 0 | 0.89 | -0.10 | 0.79 | 0.23 | +nan | 282 |
| 20261227/05 | 22 | 8 | 2.72 | -3.95 | -1.24 | -2.84 | -0.56 | 310 |
| 20261227/06 | 24 | 4 | 2.27 | 2.14 | 4.41 | 2.88 | -1.36 | 298 |
| 20261227/07 | 25 | 4 | 3.24 | -1.99 | 1.25 | -0.58 | +0.16 | 386 |
| 20261227/08 | 24 | 6 | 4.44 | -6.57 | -2.13 | -4.61 | -2.18 | 359 |
| 20261227/09 | 23 | 6 | 4.10 | 3.74 | 7.84 | 5.62 | -0.52 | 334 |
| 20261227/09 | 22 | 0 | 0.16 | -0.03 | 0.13 | 0.05 | +nan | 334 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 334 |
| 20261227/10 | 22 | 42 | 5.05 | -0.37 | 4.68 | 2.27 | -0.74 | 437 |
| 20261227/11 | 21 | 47 | 4.72 | 28.13 | 32.85 | 30.13 | +0.65 | 376 |
| 20261227/12 | 22 | 40 | 15.31 | 33.48 | 48.79 | 41.22 | -0.46 | 473 |
| 20261227/13 | 24 | 27 | 7.04 | 26.03 | 33.07 | 28.68 | +0.98 | 376 |
| 20261227/14 | 24 | 52 | 14.82 | 31.70 | 46.52 | 38.79 | -0.30 | 370 |
| 20261227/15 | 24 | 42 | 5.24 | 4.94 | 10.18 | 7.38 | -0.17 | 348 |
| 20261227/15 | 24 | 28 | 7.80 | -11.96 | -4.16 | -8.92 | +1.07 | 384 |
| 20261227/16 | 24 | 47 | 19.37 | -7.53 | 11.83 | 3.72 | -0.07 | 300 |
| 20261227/17 | 24 | 38 | 14.03 | -5.83 | 8.20 | 1.17 | -0.53 | 358 |
| 20261227/18 | 23 | 88 | 9.33 | -45.12 | -35.79 | -41.68 | -0.50 | 273 |
| 20261227/19 | 24 | 34 | 29.61 | -12.20 | 17.42 | -6.07 | -1.08 | 301 |
| 20261227/20 | 24 | 14 | 2.82 | 7.64 | 10.46 | 8.60 | -2.00 | 353 |
| 20261227/20 | 23 | 2 | 0.87 | -0.83 | 0.04 | -0.49 | +0.79 | 375 |
| 20261227/21 | 25 | 4 | 2.10 | 5.24 | 7.34 | 5.99 | +1.19 | 288 |
| 20261227/22 | 25 | 4 | 2.75 | -4.89 | -2.14 | -3.86 | -3.49 | 306 |
| 20261227/23 | 23 | 8 | 3.01 | -1.98 | 1.03 | -0.84 | -1.72 | 286 |
| 20261228/00 | 24 | 37 | 3.69 | -38.77 | -35.08 | -37.50 | -0.72 | 263 |
| 20261228/01 | 21 | 11 | 5.05 | 18.10 | 23.15 | 20.07 | +1.27 | 245 |
| 20261228/02 | 21 | 4 | 0.89 | 0.84 | 1.73 | 1.20 | -0.26 | 343 |
| 20261228/08 | 18 | 34 | 4.07 | 15.87 | 19.94 | 17.27 | -0.73 | 367 |
| 20261228/09 | 19 | 13 | 4.68 | -7.77 | -3.09 | -5.79 | -0.06 | 423 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 14.20 | -47.90 | -33.70 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.07 | -47.33 | -31.26 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.58 | -38.05 | -25.47 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.68 | -28.40 | -23.72 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.94 | -23.50 | -21.56 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.05 | -30.27 | -20.21 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.85 | -23.94 | -20.09 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.20 | -28.65 | -19.45 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 50.25 | -21.91 | 28.34 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 23.46 | 12.26 | 35.72 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 32.27 | 10.52 | 42.80 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.85 | 22.53 | 44.38 |
| O/U 7.5 Rounds | 28.67 | 17.40 | 46.07 |
| Will Jake Paul win by decision? | 7.15 | 44.96 | 52.10 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 53.07 | 69.43 | 122.51 |