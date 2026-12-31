# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 271 (234.5 h of data).
- **Reward:** $1,181.78 (pessimistic $493.84, optimistic $1,629.57).
- **Fill PnL** (marked to mid): $-634.42 on 3,126 fills, $60,662 traded.
- **Net:** $547.36, pessimistic $-140.58. That is about $56 per day (pessimistic $-14).
- **Hours with a positive net:** 167 of 271.

- **Open inventory now:** $402.01 across 26 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $499.49, pessimistic $-188.45. Inventory at liquidation $354.14 against $402.01 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +54.74% (pessimistic -14.06%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 27 markets with about $2,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $143.82 (pessimistic $57.67, optimistic $191.04).
- **Fill PnL** (marked to mid): $31.98 on 530 fills, $11,782 traded.
- **Net:** $175.80, pessimistic $89.65. That is about $198 per day (pessimistic $101).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/23 | 23 | 2 | 1.21 | -0.78 | 0.44 | -0.34 | +0.75 | 373 |
| 20261230/00 | 23 | 3 | 3.35 | -15.96 | -12.61 | -14.61 | -2.85 | 368 |
| 20261230/01 | 23 | 17 | 3.43 | -13.91 | -10.48 | -12.61 | -0.81 | 445 |
| 20261230/02 | 23 | 7 | 2.12 | 1.33 | 3.45 | 2.06 | -0.36 | 417 |
| 20261230/03 | 21 | 3 | 3.64 | 2.10 | 5.74 | 3.49 | -0.08 | 347 |
| 20261230/04 | 23 | 13 | 4.98 | 9.51 | 14.49 | 11.45 | -1.29 | 388 |
| 20261230/04 | 23 | 0 | 0.14 | 0.00 | 0.14 | 0.06 | +nan | 388 |
| 20261230/05 | 23 | 6 | 3.37 | -4.40 | -1.04 | -3.20 | -1.67 | 396 |
| 20261230/06 | 24 | 2 | 2.11 | -0.86 | 1.25 | -0.10 | +0.81 | 481 |
| 20261230/07 | 23 | 7 | 1.45 | 13.71 | 15.16 | 14.23 | -1.70 | 383 |
| 20261230/08 | 25 | 11 | 2.99 | -9.40 | -6.41 | -8.31 | -0.41 | 363 |
| 20261230/09 | 24 | 2 | 3.62 | -4.72 | -1.10 | -3.24 | -0.50 | 434 |
| 20261230/10 | 22 | 1 | 0.85 | -4.26 | -3.41 | -3.96 | -0.50 | 399 |
| 20261230/10 | 23 | 0 | 1.26 | 1.96 | 3.22 | 2.39 | +nan | 401 |
| 20261230/11 | 22 | 5 | 2.50 | -19.72 | -17.22 | -18.73 | -1.79 | 398 |
| 20261230/12 | 23 | 23 | 2.99 | -1.81 | 1.19 | -0.74 | +0.25 | 369 |
| 20261230/13 | 22 | 8 | 1.83 | 5.94 | 7.77 | 6.55 | -2.31 | 447 |
| 20261230/14 | 23 | 2 | 2.46 | -0.53 | 1.93 | 0.38 | +0.50 | 418 |
| 20261230/15 | 23 | 8 | 1.25 | 12.02 | 13.27 | 12.48 | -0.27 | 452 |
| 20261230/15 | 23 | 3 | 0.26 | -4.83 | -4.57 | -4.73 | +0.26 | 421 |
| 20261230/16 | 23 | 15 | 5.55 | -30.98 | -25.43 | -28.38 | -1.35 | 431 |
| 20261230/17 | 23 | 27 | 6.09 | -18.70 | -12.61 | -15.85 | -1.88 | 401 |
| 20261230/18 | 20 | 3 | 3.75 | -5.02 | -1.26 | -3.28 | +0.49 | 495 |
| 20261230/19 | 20 | 4 | 3.27 | 6.95 | 10.22 | 8.34 | -1.82 | 532 |
| 20261230/20 | 20 | 19 | 3.54 | -10.65 | -7.11 | -9.11 | -2.07 | 471 |
| 20261230/21 | 21 | 2 | 1.32 | 2.99 | 4.31 | 3.62 | -0.56 | 407 |
| 20261231/00 | 19 | 1 | 2.12 | 2.58 | 4.71 | 3.30 | +1.45 | 411 |
| 20261231/01 | 19 | 10 | 4.36 | -18.90 | -14.53 | -17.13 | -0.86 | 100 |
| 20261231/02 | 23 | 13 | 4.00 | 0.76 | 4.76 | 2.45 | -0.22 | 131 |
| 20261231/03 | 22 | 11 | 4.23 | -7.56 | -3.33 | -5.74 | +0.20 | 276 |
| 20261231/04 | 22 | 16 | 8.16 | 9.67 | 17.83 | 12.82 | +0.14 | 369 |
| 20261231/05 | 21 | 41 | 13.14 | -7.25 | 5.90 | -1.59 | -1.60 | 494 |
| 20261231/05 | 22 | 15 | 13.94 | -7.94 | 6.00 | -1.62 | +0.78 | 376 |
| 20261231/06 | 26 | 13 | 5.29 | 0.67 | 5.96 | 2.70 | -1.51 | 329 |
| 20261231/07 | 26 | 23 | 6.29 | -23.98 | -17.69 | -21.62 | +0.07 | 460 |
| 20261231/08 | 27 | 30 | 5.74 | 11.00 | 16.74 | 13.10 | -0.19 | 318 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.33 | -32.00 | -28.67 |
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.25 | -28.40 | -24.15 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.27 | -28.28 | -24.01 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.80 | -28.65 | -19.85 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 6.60 | -25.54 | -18.94 |
| Will the Ornn H200 Index be between $4.50 and $5.00 on December 31, 2026? | 3.14 | -21.68 | -18.54 |
| Will Magnus Carlsen win the 2026 FIDE World Blitz Open Championship? | 1.88 | -17.07 | -15.18 |
| US x Cuba military clash in 2026? | 9.58 | 24.42 | 34.00 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 34.93 | -0.31 | 34.62 |
| Will 4 Jensen Huang affairs be reported by December 31? | 28.64 | 13.41 | 42.05 |
| US x Iran effective ceasefire continues through January 8, 2027? | 11.58 | 31.84 | 43.42 |
| O/U 7.5 Rounds | 25.72 | 17.75 | 43.47 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 21.30 | 25.45 | 46.75 |
| Will Magnus Carlsen win the 2026 FIDE World Rapid Open Championship? | 7.57 | 40.83 | 48.40 |
| Israel x Iran ceasefire continues through January 31, 2027? | 10.81 | 86.98 | 97.79 |