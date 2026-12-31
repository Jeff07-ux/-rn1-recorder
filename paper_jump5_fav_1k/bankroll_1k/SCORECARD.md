# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 271 (234.5 h of data).
- **Reward:** $1,005.28 (pessimistic $415.24, optimistic $1,413.32).
- **Fill PnL** (marked to mid): $-680.35 on 2,766 fills, $54,131 traded.
- **Net:** $324.93, pessimistic $-265.10. That is about $33 per day (pessimistic $-27).
- **Hours with a positive net:** 164 of 271.

- **Open inventory now:** $476.87 across 24 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $311.82, pessimistic $-278.21. Inventory at liquidation $463.76 against $476.87 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +32.49% (pessimistic -26.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 25 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $144.98 (pessimistic $59.66, optimistic $197.84).
- **Fill PnL** (marked to mid): $-111.17 on 429 fills, $9,388 traded.
- **Net:** $33.81, pessimistic $-51.51. That is about $38 per day (pessimistic $-58).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/12 | 23 | 50 | 4.14 | -5.21 | -1.08 | -3.68 | -0.75 | 386 |
| 20261231/13 | 25 | 15 | 5.42 | -13.28 | -7.87 | -11.43 | -1.05 | 312 |
| 20261231/14 | 25 | 1 | 4.37 | 0.17 | 4.54 | 1.78 | +0.50 | 367 |
| 20261231/15 | 26 | 7 | 2.80 | 8.59 | 11.39 | 9.48 | +2.10 | 505 |
| 20261231/16 | 24 | 1 | 1.91 | -17.32 | -15.42 | -16.72 | +2.00 | 479 |
| 20261231/16 | 27 | 3 | 1.89 | 0.38 | 2.28 | 1.03 | +0.51 | 495 |
| 20261231/17 | 27 | 11 | 4.61 | -9.02 | -4.41 | -7.03 | -2.24 | 557 |
| 20261231/18 | 25 | 22 | 5.55 | -13.06 | -7.51 | -10.48 | -0.36 | 477 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 31, 2027? | 0.33 | -34.37 | -34.04 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.62 | -32.00 | -29.38 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.94 | -30.40 | -26.46 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.38 | -28.28 | -24.90 |
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 7.21 | -28.65 | -21.44 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.37 | -34.76 | -20.39 |
| Will Trump veto the chip export bill? | 14.94 | -34.37 | -19.44 |
| US x Cuba military clash in 2026? | 8.02 | 19.60 | 27.62 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.90 | 13.52 | 31.42 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 13.01 | 19.11 | 32.11 |
| US x Cuba effective ceasefire continues through January 8, 2027? | 9.26 | 24.80 | 34.06 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| Will 4 Jensen Huang affairs be reported by December 31? | 25.87 | 14.30 | 40.18 |
| O/U 7.5 Rounds | 26.34 | 17.40 | 43.74 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.73 | 16.15 | 49.88 |