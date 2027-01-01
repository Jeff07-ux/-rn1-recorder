# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 286 (247.1 h of data).
- **Reward:** $1,115.50 (pessimistic $456.65, optimistic $1,570.96).
- **Fill PnL** (marked to mid): $-792.66 on 3,095 fills, $61,095 traded.
- **Net:** $322.84, pessimistic $-336.01. That is about $31 per day (pessimistic $-33).
- **Hours with a positive net:** 172 of 286.

- **Open inventory now:** $344.78 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $315.57, pessimistic $-343.28. Inventory at liquidation $337.51 against $344.78 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +32.28% (pessimistic -33.60%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 26 markets with about $2,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $147.22 (pessimistic $55.49, optimistic $209.91).
- **Fill PnL** (marked to mid): $-170.34 on 464 fills, $9,912 traded.
- **Net:** $-23.12, pessimistic $-114.85. That is about $-27 per day (pessimistic $-133).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/19 | 24 | 30 | 6.86 | -5.00 | 1.86 | -2.57 | -0.93 | 510 |
| 20261231/20 | 23 | 16 | 5.39 | -42.86 | -37.48 | -40.85 | -1.25 | 469 |
| 20261231/21 | 24 | 46 | 9.06 | -17.87 | -8.81 | -14.07 | +0.21 | 446 |
| 20261231/21 | 23 | 5 | 1.13 | -8.13 | -6.99 | -7.71 | +0.31 | 472 |
| 20261231/22 | 24 | 10 | 7.03 | -3.60 | 3.42 | -1.06 | +0.10 | 405 |
| 20261231/23 | 24 | 83 | 20.06 | 36.73 | 56.80 | 44.51 | +1.13 | 469 |
| 20270101/00 | 25 | 18 | 9.27 | -24.84 | -15.58 | -21.29 | -2.32 | 257 |
| 20270101/01 | 27 | 20 | 13.46 | 15.81 | 29.27 | 20.90 | -0.99 | 284 |
| 20270101/02 | 27 | 15 | 11.31 | -19.34 | -8.03 | -14.81 | -0.68 | 370 |
| 20270101/03 | 26 | 7 | 4.08 | -3.04 | 1.04 | -1.49 | -1.62 | 421 |
| 20270101/09 | 25 | 5 | 0.91 | -30.36 | -29.45 | -30.06 | -0.74 | 463 |
| 20270101/10 | 24 | 40 | 5.26 | -6.33 | -1.07 | -4.42 | -0.21 | 377 |
| 20270101/11 | 25 | 10 | 4.44 | 2.61 | 7.05 | 3.93 | -0.34 | 359 |
| 20270101/12 | 28 | 7 | 5.07 | -1.09 | 3.98 | 0.76 | -0.23 | 417 |
| 20270101/13 | 26 | 17 | 6.89 | -5.01 | 1.88 | -2.68 | -1.45 | 345 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Ornn H200 Index be between $4.50 and $5.00 on December 31, 2026? | 5.50 | -47.81 | -42.31 |
| US x Iran effective ceasefire continues through January 8, 2027? | 6.22 | -42.27 | -36.06 |
| US x Iran effective ceasefire continues through January 31, 2027? | 5.44 | -39.62 | -34.18 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 2.62 | -32.00 | -29.38 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.94 | -30.40 | -26.46 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.38 | -28.28 | -24.90 |
| US x Iran effective ceasefire continues through January 3, 2027? | 4.56 | -28.40 | -23.84 |
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 13.25 | 17.12 | 30.37 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.90 | 13.52 | 31.42 |
| Israel x Iran ceasefire continues through January 2, 2027? | 15.24 | 16.88 | 32.11 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.58 | 32.14 | 36.73 |
| O/U 7.5 Rounds | 26.34 | 17.40 | 43.74 |
| Israel x Iran ceasefire continues through January 31, 2027? | 17.67 | 31.61 | 49.28 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.73 | 16.15 | 49.88 |
| Will 4 Jensen Huang affairs be reported by December 31? | 26.12 | 41.62 | 67.74 |