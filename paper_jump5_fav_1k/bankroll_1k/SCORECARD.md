# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 263 (227.4 h of data).
- **Reward:** $974.60 (pessimistic $403.55, optimistic $1,370.47).
- **Fill PnL** (marked to mid): $-631.60 on 2,656 fills, $51,709 traded.
- **Net:** $343.00, pessimistic $-228.05. That is about $36 per day (pessimistic $-24).
- **Hours with a positive net:** 161 of 263.

- **Open inventory now:** $471.67 across 22 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $329.14, pessimistic $-241.91. Inventory at liquidation $457.81 against $471.67 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +34.30% (pessimistic -22.80%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $133.33 (pessimistic $55.21, optimistic $182.12).
- **Fill PnL** (marked to mid): $-62.94 on 377 fills, $8,173 traded.
- **Net:** $70.39, pessimistic $-7.73. That is about $79 per day (pessimistic $-9).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/09 | 25 | 3 | 2.15 | -5.46 | -3.30 | -4.74 | +0.20 | 315 |
| 20261229/10 | 25 | 2 | 3.11 | -0.69 | 2.42 | 0.62 | +0.62 | 379 |
| 20261229/11 | 25 | 3 | 1.35 | -4.28 | -2.93 | -3.87 | -2.22 | 321 |
| 20261229/18 | 18 | 12 | 1.33 | 5.45 | 6.77 | 5.89 | +1.02 | 495 |
| 20261229/19 | 21 | 3 | 1.62 | -1.82 | -0.20 | -1.24 | +0.00 | 402 |
| 20261229/20 | 22 | 9 | 3.31 | -6.86 | -3.55 | -5.54 | -0.54 | 360 |
| 20261229/21 | 23 | 7 | 1.89 | -0.76 | 1.13 | -0.05 | -0.60 | 361 |
| 20261229/22 | 21 | 2 | 2.46 | -0.63 | 1.83 | 0.27 | +2.50 | 364 |
| 20261229/23 | 22 | 8 | 1.41 | -3.81 | -2.40 | -3.24 | -1.91 | 449 |
| 20261229/23 | 21 | 1 | 0.97 | 1.23 | 2.19 | 1.60 | +0.50 | 387 |
| 20261230/00 | 21 | 3 | 2.23 | -14.67 | -12.44 | -13.69 | -4.99 | 360 |
| 20261230/01 | 21 | 12 | 2.38 | 0.41 | 2.79 | 1.28 | -0.46 | 464 |
| 20261230/02 | 21 | 11 | 3.22 | -2.85 | 0.38 | -1.82 | -1.47 | 424 |
| 20261230/03 | 20 | 4 | 3.26 | 0.55 | 3.81 | 1.73 | -0.23 | 292 |
| 20261230/04 | 23 | 8 | 3.50 | 1.13 | 4.63 | 2.44 | -1.67 | 323 |
| 20261230/04 | 21 | 0 | 0.11 | 0.00 | 0.11 | 0.04 | +nan | 323 |
| 20261230/05 | 21 | 2 | 2.59 | -0.72 | 1.87 | 0.24 | -1.75 | 321 |
| 20261230/06 | 21 | 1 | 1.53 | -0.03 | 1.51 | 0.58 | +0.50 | 345 |
| 20261230/07 | 21 | 2 | 2.69 | 4.44 | 7.13 | 5.13 | +0.50 | 250 |
| 20261230/08 | 22 | 3 | 3.80 | -3.73 | 0.07 | -2.26 | -0.37 | 260 |
| 20261230/09 | 22 | 2 | 2.97 | -2.83 | 0.14 | -1.57 | -1.00 | 280 |
| 20261230/10 | 23 | 0 | 0.66 | -3.68 | -3.02 | -3.45 | +nan | 276 |
| 20261230/10 | 23 | 5 | 1.59 | 0.71 | 2.29 | 1.23 | +0.34 | 283 |
| 20261230/11 | 23 | 5 | 2.74 | -15.37 | -12.63 | -14.35 | -5.44 | 308 |
| 20261230/12 | 24 | 13 | 2.91 | 4.16 | 7.07 | 5.14 | +0.31 | 422 |
| 20261230/13 | 21 | 4 | 2.20 | -14.86 | -12.66 | -14.06 | -4.43 | 455 |
| 20261230/14 | 22 | 5 | 2.16 | 7.81 | 9.97 | 8.59 | +0.18 | 418 |
| 20261230/15 | 23 | 10 | 1.28 | 2.84 | 4.12 | 3.30 | -0.11 | 447 |
| 20261230/15 | 22 | 0 | 0.44 | -3.90 | -3.46 | -3.74 | +nan | 443 |
| 20261230/16 | 22 | 11 | 1.72 | 7.48 | 9.20 | 8.10 | -2.01 | 467 |
| 20261230/17 | 22 | 7 | 2.97 | -3.99 | -1.02 | -2.83 | -0.68 | 336 |
| 20261230/18 | 22 | 8 | 5.35 | -0.06 | 5.29 | 2.24 | -0.24 | 324 |
| 20261230/19 | 22 | 3 | 3.20 | -1.37 | 1.84 | -0.08 | -8.00 | 330 |
| 20261230/20 | 23 | 12 | 3.75 | -29.18 | -25.43 | -27.68 | -2.77 | 504 |
| 20261230/21 | 21 | 5 | 1.07 | 9.75 | 10.82 | 10.20 | -0.12 | 461 |
| 20261231/00 | 19 | 43 | 1.67 | -32.28 | -30.60 | -31.70 | +0.43 | 480 |
| 20261231/01 | 20 | 9 | 3.57 | -9.24 | -5.67 | -7.75 | -1.13 | 346 |
| 20261231/02 | 21 | 17 | 3.57 | 2.67 | 6.24 | 4.30 | +0.15 | 241 |
| 20261231/03 | 21 | 8 | 4.66 | 5.89 | 10.56 | 7.99 | +0.39 | 260 |
| 20261231/04 | 22 | 20 | 13.47 | 11.47 | 24.93 | 16.95 | -0.04 | 289 |
| 20261231/05 | 21 | 42 | 9.50 | -1.30 | 8.20 | 2.80 | +0.25 | 394 |
| 20261231/05 | 21 | 13 | 14.85 | 5.29 | 20.15 | 12.31 | +0.50 | 373 |
| 20261231/06 | 20 | 25 | 21.06 | 22.00 | 43.07 | 31.59 | -0.60 | 486 |
| 20261231/07 | 20 | 26 | 11.36 | -25.93 | -14.57 | -21.50 | -1.38 | 486 |
| 20261231/08 | 21 | 17 | 3.63 | 3.81 | 7.44 | 5.11 | -0.59 | 435 |
| 20261231/09 | 21 | 28 | 7.11 | 15.03 | 22.14 | 17.60 | +0.47 | 434 |
| 20261231/10 | 21 | 26 | 5.50 | -29.77 | -24.27 | -27.70 | -0.23 | 432 |
| 20261231/11 | 23 | 25 | 6.32 | -9.27 | -2.95 | -6.89 | -0.87 | 472 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 31, 2027? | 0.33 | -35.72 | -35.39 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.62 | -32.00 | -29.38 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.94 | -30.40 | -26.46 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.38 | -28.28 | -24.90 |
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 7.21 | -28.65 | -21.44 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.37 | -34.76 | -20.39 |
| Will Trump veto the chip export bill? | 14.94 | -34.37 | -19.44 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 23.06 | 6.91 | 29.98 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 12.86 | 18.11 | 30.97 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.90 | 13.52 | 31.42 |
| US x Cuba effective ceasefire continues through January 8, 2027? | 9.04 | 24.62 | 33.66 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| O/U 7.5 Rounds | 26.34 | 17.40 | 43.74 |
| Will 4 Jensen Huang affairs be reported by December 31? | 25.00 | 23.96 | 48.96 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.73 | 16.15 | 49.88 |