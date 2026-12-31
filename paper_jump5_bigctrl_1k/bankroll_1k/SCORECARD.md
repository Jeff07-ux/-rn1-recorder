# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 260 (224.4 h of data).
- **Reward:** $1,145.88 (pessimistic $477.13, optimistic $1,593.79).
- **Fill PnL** (marked to mid): $-744.74 on 2,780 fills, $54,601 traded.
- **Net:** $401.14, pessimistic $-267.61. That is about $43 per day (pessimistic $-29).
- **Hours with a positive net:** 155 of 260.

- **Open inventory now:** $470.31 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $388.17, pessimistic $-280.58. Inventory at liquidation $457.34 against $470.31 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +40.11% (pessimistic -26.76%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $114.83 (pessimistic $48.27, optimistic $156.74).
- **Fill PnL** (marked to mid): $-100.59 on 306 fills, $6,372 traded.
- **Net:** $14.24, pessimistic $-52.32. That is about $16 per day (pessimistic $-60).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/02 | 22 | 13 | 3.98 | 2.72 | 6.70 | 4.41 | +0.60 | 503 |
| 20261231/03 | 21 | 9 | 4.03 | 4.41 | 8.44 | 6.12 | +0.33 | 470 |
| 20261231/04 | 23 | 9 | 6.92 | 2.53 | 9.45 | 5.27 | +0.14 | 362 |
| 20261231/05 | 22 | 29 | 8.30 | 0.60 | 8.89 | 4.11 | +0.12 | 412 |
| 20261231/05 | 22 | 4 | 10.28 | -2.11 | 8.17 | 2.52 | -0.14 | 443 |
| 20261231/06 | 22 | 48 | 18.04 | 13.30 | 31.34 | 22.23 | -0.77 | 256 |
| 20261231/07 | 22 | 18 | 13.60 | -26.24 | -12.64 | -20.74 | -3.12 | 457 |
| 20261231/08 | 22 | 9 | 3.30 | -0.67 | 2.62 | 0.49 | +0.33 | 467 |
| 20261231/09 | 23 | 33 | 5.32 | 2.44 | 7.77 | 4.49 | +0.56 | 470 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 31, 2027? | 0.45 | -48.72 | -48.27 |
| Will Trump veto the chip export bill? | 14.20 | -47.90 | -33.70 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.07 | -47.33 | -31.26 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.58 | -38.05 | -25.47 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.68 | -28.40 | -23.72 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 1.94 | -23.50 | -21.56 |
| Will the Houthis successfully target shipping by December 31, 2026? | 10.05 | -30.27 | -20.21 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.85 | -23.94 | -20.09 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 23.46 | 12.26 | 35.72 |
| Will Spider-Man die in Avengers: Doomsday? | 5.58 | 30.25 | 35.83 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 16.43 | 21.41 | 37.84 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.07 | 9.32 | 42.39 |
| O/U 7.5 Rounds | 28.67 | 17.40 | 46.07 |
| Will Jake Paul win by decision? | 7.15 | 44.96 | 52.10 |
| Will 4 Jensen Huang affairs be reported by December 31? | 27.86 | 39.55 | 67.41 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 53.07 | 69.43 | 122.51 |