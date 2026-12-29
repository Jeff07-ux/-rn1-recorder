# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 217 (186.7 h of data).
- **Reward:** $908.46 (pessimistic $380.35, optimistic $1,250.75).
- **Fill PnL** (marked to mid): $-519.40 on 2,176 fills, $42,018 traded.
- **Net:** $389.06, pessimistic $-139.05. That is about $50 per day (pessimistic $-18).
- **Hours with a positive net:** 131 of 217.

- **Open inventory now:** $435.96 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $370.35, pessimistic $-157.76. Inventory at liquidation $417.25 against $435.96 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +38.91% (pessimistic -13.90%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $125.94 (pessimistic $50.14, optimistic $176.78).
- **Fill PnL** (marked to mid): $26.59 on 321 fills, $6,105 traded.
- **Net:** $152.53, pessimistic $76.72. That is about $180 per day (pessimistic $91).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/04 | 21 | 0 | 0.88 | 0.71 | 1.58 | 1.05 | +nan | 332 |
| 20261227/05 | 19 | 7 | 2.59 | -6.37 | -3.78 | -5.32 | -0.43 | 313 |
| 20261227/06 | 22 | 4 | 1.70 | 2.81 | 4.51 | 3.28 | -1.43 | 274 |
| 20261227/07 | 23 | 4 | 2.87 | -1.92 | 0.95 | -0.65 | +0.16 | 362 |
| 20261227/08 | 22 | 4 | 3.95 | -9.28 | -5.33 | -7.58 | -2.40 | 321 |
| 20261227/09 | 21 | 5 | 3.79 | 0.83 | 4.61 | 2.44 | -0.56 | 341 |
| 20261227/09 | 20 | 0 | 0.13 | -0.03 | 0.10 | 0.02 | +nan | 341 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 341 |
| 20261227/10 | 20 | 36 | 5.40 | -17.67 | -12.27 | -14.85 | -1.00 | 433 |
| 20261227/11 | 19 | 38 | 3.76 | 14.05 | 17.81 | 15.59 | -0.62 | 450 |
| 20261227/12 | 19 | 43 | 6.51 | 12.71 | 19.21 | 15.85 | +0.41 | 485 |
| 20261227/13 | 21 | 61 | 5.92 | 4.45 | 10.38 | 6.64 | +0.18 | 392 |
| 20261227/14 | 23 | 40 | 7.74 | 44.60 | 52.34 | 47.89 | +0.08 | 485 |
| 20261227/15 | 22 | 39 | 2.32 | -19.89 | -17.57 | -18.99 | -0.15 | 410 |
| 20261227/15 | 22 | 18 | 5.48 | -34.18 | -28.70 | -32.03 | +0.85 | 412 |
| 20261227/16 | 22 | 19 | 11.22 | 19.74 | 30.96 | 26.39 | -1.93 | 375 |
| 20261227/17 | 23 | 31 | 10.25 | 13.88 | 24.12 | 17.95 | -0.75 | 273 |
| 20261227/18 | 23 | 41 | 5.64 | -32.52 | -26.88 | -30.28 | +0.39 | 244 |
| 20261227/19 | 22 | 43 | 31.07 | -39.65 | -8.58 | -32.93 | -1.76 | 258 |
| 20261227/20 | 23 | 15 | 3.21 | 4.61 | 7.82 | 5.76 | -3.67 | 329 |
| 20261227/20 | 21 | 2 | 1.01 | 0.73 | 1.74 | 1.07 | +0.79 | 352 |
| 20261227/21 | 23 | 5 | 3.59 | 2.79 | 6.38 | 4.08 | +1.17 | 262 |
| 20261227/22 | 24 | 9 | 5.19 | -4.69 | 0.50 | -3.05 | -2.39 | 323 |
| 20261227/23 | 22 | 10 | 3.44 | -1.14 | 2.31 | 0.18 | -2.16 | 301 |
| 20261228/00 | 21 | 30 | 3.90 | 2.05 | 5.96 | 3.41 | -1.05 | 253 |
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
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 8.70 | -23.71 | -15.01 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.71 | 14.75 | 31.46 |
| US strike on Cuba by December 31? | 31.38 | 4.46 | 35.84 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 23.79 | 17.01 | 40.80 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 32.99 | 17.17 | 50.16 |
| Will Jake Paul win by decision? | 6.91 | 44.96 | 51.86 |
| O/U 7.5 Rounds | 27.01 | 26.71 | 53.72 |
| Will 4 Jensen Huang affairs be reported by December 31? | 23.03 | 33.42 | 56.45 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 51.57 | 9.91 | 61.48 |