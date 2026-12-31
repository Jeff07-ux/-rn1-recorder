# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 251 (216.3 h of data).
- **Reward:** $1,072.12 (pessimistic $445.23, optimistic $1,494.41).
- **Fill PnL** (marked to mid): $-741.72 on 2,608 fills, $50,931 traded.
- **Net:** $330.39, pessimistic $-296.50. That is about $37 per day (pessimistic $-33).
- **Hours with a positive net:** 147 of 251.

- **Open inventory now:** $466.81 across 18 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $311.61, pessimistic $-315.28. Inventory at liquidation $448.03 against $466.81 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +33.04% (pessimistic -29.65%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $73.46 (pessimistic $29.15, optimistic $104.05).
- **Fill PnL** (marked to mid): $-85.89 on 176 fills, $3,850 traded.
- **Net:** $-12.44, pessimistic $-56.75. That is about $-15 per day (pessimistic $-67).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/00 | 19 | 7 | 2.76 | -1.97 | 0.78 | -0.98 | +0.53 | 624 |
| 20261229/00 | 18 | 1 | 0.90 | 1.32 | 2.22 | 1.64 | -0.00 | 616 |
| 20261229/01 | 17 | 6 | 1.87 | -17.15 | -15.28 | -16.50 | -2.30 | 458 |
| 20261229/02 | 18 | 8 | 1.89 | 3.48 | 5.38 | 4.14 | +0.76 | 376 |
| 20261229/03 | 18 | 5 | 2.99 | 2.95 | 5.95 | 4.16 | +0.66 | 471 |
| 20261229/04 | 20 | 39 | 29.75 | -7.36 | 22.39 | 4.88 | -0.36 | 557 |
| 20261229/05 | 20 | 7 | 7.83 | -1.11 | 6.72 | 1.81 | +0.10 | 619 |
| 20261229/05 | 20 | 0 | 0.23 | 0.35 | 0.59 | 0.45 | +nan | 619 |
| 20261229/06 | 20 | 14 | 4.57 | -0.19 | 4.38 | 1.09 | -2.25 | 556 |
| 20261229/07 | 22 | 27 | 9.72 | -1.48 | 8.24 | 1.98 | -0.16 | 438 |
| 20261229/08 | 22 | 2 | 5.58 | -2.30 | 3.28 | -0.25 | -0.75 | 428 |
| 20261229/09 | 23 | 12 | 3.18 | -12.33 | -9.15 | -11.24 | -0.44 | 367 |
| 20261229/10 | 26 | 1 | 4.31 | -3.63 | 0.68 | -2.02 | +0.50 | 407 |
| 20261229/11 | 25 | 2 | 1.47 | -3.32 | -1.85 | -2.91 | -0.25 | 349 |
| 20261229/18 | 16 | 10 | 1.45 | -7.48 | -6.03 | -6.98 | +0.58 | 425 |
| 20261229/19 | 18 | 1 | 2.72 | 0.51 | 3.23 | 1.57 | +1.00 | 261 |
| 20261229/20 | 22 | 4 | 3.76 | -9.40 | -5.64 | -7.92 | +0.07 | 199 |
| 20261229/21 | 23 | 2 | 3.36 | -4.23 | -0.87 | -2.92 | -4.00 | 219 |
| 20261229/22 | 20 | 6 | 3.97 | 1.61 | 5.59 | 3.10 | +0.17 | 237 |
| 20261229/23 | 22 | 4 | 1.56 | -4.22 | -2.66 | -3.57 | -0.48 | 276 |
| 20261229/23 | 22 | 3 | 1.39 | -2.61 | -1.22 | -2.11 | +0.17 | 365 |
| 20261230/00 | 21 | 2 | 3.09 | -16.36 | -13.27 | -15.03 | -3.50 | 335 |
| 20261230/01 | 21 | 13 | 4.35 | -3.78 | 0.57 | -2.19 | -0.57 | 373 |
| 20261230/02 | 21 | 9 | 3.32 | 1.01 | 4.33 | 2.16 | -0.69 | 416 |
| 20261230/03 | 20 | 9 | 5.24 | 4.86 | 10.11 | 6.89 | -0.41 | 366 |
| 20261230/04 | 22 | 12 | 5.30 | 11.37 | 16.67 | 13.47 | -0.85 | 288 |
| 20261230/04 | 24 | 0 | 0.18 | 0.00 | 0.18 | 0.07 | +nan | 288 |
| 20261230/05 | 24 | 6 | 4.65 | -5.93 | -1.28 | -4.17 | -1.67 | 295 |
| 20261230/06 | 25 | 1 | 3.91 | -3.17 | 0.74 | -1.59 | +1.50 | 283 |
| 20261230/07 | 24 | 6 | 2.75 | 4.17 | 6.92 | 5.21 | -3.04 | 273 |
| 20261230/08 | 26 | 7 | 5.36 | 4.51 | 9.87 | 6.71 | -0.33 | 276 |
| 20261230/09 | 25 | 0 | 4.18 | -3.69 | 0.49 | -1.96 | +nan | 273 |
| 20261230/10 | 23 | 1 | 0.81 | -0.44 | 0.37 | -0.17 | -0.50 | 289 |
| 20261230/10 | 24 | 4 | 1.96 | -1.40 | 0.55 | -0.68 | +0.03 | 288 |
| 20261230/11 | 26 | 6 | 2.99 | -12.59 | -9.61 | -11.46 | -3.91 | 395 |
| 20261230/12 | 26 | 18 | 3.80 | -4.19 | -0.40 | -2.72 | +0.41 | 374 |
| 20261230/13 | 23 | 10 | 2.56 | -8.07 | -5.51 | -7.10 | -1.91 | 437 |
| 20261230/14 | 22 | 5 | 2.93 | 10.10 | 13.02 | 11.30 | -0.34 | 395 |
| 20261230/15 | 24 | 8 | 1.29 | 10.26 | 11.55 | 10.72 | -0.66 | 442 |
| 20261230/15 | 23 | 0 | 0.30 | -4.60 | -4.29 | -4.49 | +nan | 437 |
| 20261230/16 | 22 | 2 | 3.64 | -7.08 | -3.45 | -5.59 | -0.07 | 352 |
| 20261230/17 | 23 | 6 | 3.30 | 4.82 | 8.12 | 6.11 | +0.22 | 363 |
| 20261230/18 | 23 | 6 | 4.69 | 1.41 | 6.11 | 3.49 | +0.04 | 301 |
| 20261230/19 | 23 | 0 | 2.53 | -1.79 | 0.74 | -0.95 | +nan | 299 |
| 20261230/20 | 24 | 10 | 4.03 | -19.59 | -15.55 | -18.07 | -1.71 | 431 |
| 20261230/21 | 22 | 2 | 0.86 | 6.45 | 7.31 | 6.83 | -0.75 | 381 |
| 20261231/00 | 20 | 48 | 2.47 | -56.72 | -54.25 | -55.63 | +0.13 | 402 |
| 20261231/01 | 22 | 9 | 3.74 | -14.58 | -10.84 | -12.99 | -2.07 | 467 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 31, 2027? | 0.45 | -55.65 | -55.21 |
| Will Trump veto the chip export bill? | 14.20 | -47.90 | -33.70 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.07 | -47.33 | -31.26 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.58 | -38.05 | -25.47 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.68 | -28.40 | -23.72 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.94 | -23.50 | -21.56 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.05 | -30.27 | -20.21 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.85 | -23.94 | -20.09 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 23.46 | 12.26 | 35.72 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 16.32 | 21.41 | 37.74 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.07 | 9.32 | 42.39 |
| O/U 7.5 Rounds | 28.67 | 17.40 | 46.07 |
| Will Jake Paul win by decision? | 7.15 | 44.96 | 52.10 |
| Will 4 Jensen Huang affairs be reported by December 31? | 26.35 | 31.24 | 57.59 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 53.07 | 69.43 | 122.51 |