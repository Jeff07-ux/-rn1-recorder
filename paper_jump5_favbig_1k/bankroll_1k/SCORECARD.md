# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 130 (112.2 h of data).
- **Reward:** $485.45 (pessimistic $209.45, optimistic $684.06).
- **Fill PnL** (marked to mid): $-299.85 on 1,026 fills, $19,331 traded.
- **Net:** $185.59, pessimistic $-90.40. That is about $40 per day (pessimistic $-19).
- **Hours with a positive net:** 75 of 130.

- **Open inventory now:** $496.98 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $172.97, pessimistic $-103.02. Inventory at liquidation $484.36 against $496.98 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +18.56% (pessimistic -9.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $63.64 (pessimistic $28.14, optimistic $88.66).
- **Fill PnL** (marked to mid): $-51.29 on 168 fills, $3,298 traded.
- **Net:** $12.35, pessimistic $-23.15. That is about $14 per day (pessimistic $-27).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/02 | 16 | 5 | 3.57 | -26.67 | -23.11 | -25.19 | -1.32 | 377 |
| 20261224/03 | 18 | 0 | 2.51 | 4.89 | 7.40 | 5.88 | +nan | 382 |
| 20261224/04 | 18 | 3 | 2.61 | 1.88 | 4.49 | 2.88 | +2.00 | 346 |
| 20261224/05 | 18 | 14 | 4.69 | 21.90 | 26.59 | 24.71 | -1.63 | 414 |
| 20261224/06 | 17 | 5 | 4.74 | 4.56 | 9.30 | 6.64 | +0.04 | 386 |
| 20261224/10 | 15 | 0 | 0.07 | 8.18 | 8.25 | 8.21 | +nan | 394 |
| 20261224/11 | 18 | 5 | 2.60 | -12.30 | -9.71 | -10.95 | -25.16 | 393 |
| 20261224/12 | 17 | 2 | 3.17 | -15.10 | -11.93 | -14.13 | +0.38 | 365 |
| 20261224/13 | 18 | 2 | 4.95 | 5.56 | 10.51 | 8.10 | -2.00 | 382 |
| 20261224/14 | 17 | 5 | 4.23 | 1.61 | 5.84 | 3.48 | -1.44 | 374 |
| 20261224/15 | 16 | 10 | 4.53 | -40.10 | -35.57 | -37.88 | -6.75 | 433 |
| 20261224/16 | 15 | 2 | 1.71 | -27.20 | -25.49 | -26.54 | +0.05 | 427 |
| 20261224/16 | 17 | 4 | 2.12 | -2.60 | -0.48 | -1.52 | -3.80 | 590 |
| 20261224/17 | 17 | 32 | 2.62 | 17.13 | 19.75 | 18.15 | -2.96 | 279 |
| 20261224/18 | 21 | 13 | 2.89 | -0.35 | 2.54 | 0.71 | +0.13 | 273 |
| 20261224/19 | 18 | 0 | 2.24 | 2.69 | 4.93 | 3.54 | +nan | 275 |
| 20261224/20 | 20 | 12 | 3.49 | -13.51 | -10.01 | -12.01 | -1.14 | 502 |
| 20261224/21 | 16 | 1 | 1.68 | 4.63 | 6.31 | 5.28 | -0.00 | 559 |
| 20261224/21 | 17 | 0 | 0.43 | -4.74 | -4.31 | -4.53 | +nan | 554 |
| 20261224/22 | 18 | 36 | 5.24 | -21.89 | -16.65 | -19.41 | +0.17 | 632 |
| 20261224/23 | 14 | 11 | 3.62 | 2.73 | 6.34 | 3.89 | -0.57 | 550 |
| 20261225/00 | 15 | 2 | 1.71 | 16.69 | 18.40 | 17.37 | -1.54 | 519 |
| 20261225/01 | 14 | 3 | 1.89 | 5.68 | 7.58 | 6.46 | +0.50 | 446 |
| 20261225/02 | 16 | 5 | 2.06 | 5.19 | 7.25 | 6.00 | -3.00 | 282 |
| 20261225/03 | 16 | 0 | 1.10 | -0.53 | 0.57 | -0.10 | +nan | 281 |
| 20261225/03 | 15 | 0 | 1.85 | -0.66 | 1.18 | -0.01 | +nan | 247 |
| 20261225/04 | 16 | 6 | 3.17 | -10.73 | -7.56 | -9.85 | -5.31 | 264 |
| 20261225/05 | 16 | 4 | 2.77 | -3.60 | -0.83 | -2.49 | -1.19 | 380 |
| 20261225/06 | 16 | 3 | 2.23 | -14.95 | -12.72 | -14.11 | -1.75 | 316 |
| 20261225/07 | 16 | 2 | 3.61 | 1.33 | 4.94 | 2.80 | -2.50 | 357 |
| 20261225/08 | 15 | 2 | 1.19 | 4.49 | 5.68 | 4.93 | +1.00 | 405 |
| 20261225/08 | 14 | 2 | 0.69 | 1.62 | 2.31 | 1.87 | +1.00 | 482 |
| 20261225/09 | 14 | 2 | 1.58 | -4.94 | -3.36 | -4.33 | -4.10 | 428 |
| 20261225/10 | 15 | 3 | 1.84 | -1.06 | 0.78 | -0.40 | -0.47 | 439 |
| 20261225/11 | 14 | 0 | 4.55 | 0.27 | 4.82 | 2.85 | +nan | 439 |
| 20261225/12 | 14 | 10 | 3.12 | 1.86 | 4.98 | 3.00 | -3.77 | 489 |
| 20261225/13 | 15 | 0 | 1.77 | 2.05 | 3.82 | 2.76 | +nan | 491 |
| 20261225/17 | 15 | 0 | 1.41 | -1.86 | -0.45 | -1.29 | +nan | 489 |
| 20261225/18 | 16 | 0 | 2.55 | -3.89 | -1.34 | -2.84 | +nan | 482 |
| 20261225/19 | 16 | 1 | 2.73 | -3.64 | -0.92 | -2.60 | -1.50 | 479 |
| 20261225/20 | 16 | 1 | 2.46 | 3.03 | 5.50 | 4.16 | +2.00 | 455 |
| 20261225/21 | 16 | 2 | 3.46 | -28.79 | -25.33 | -26.57 | -8.75 | 489 |
| 20261225/22 | 16 | 15 | 2.34 | -0.83 | 1.51 | 0.23 | +0.34 | 484 |
| 20261225/22 | 15 | 10 | 0.26 | 3.36 | 3.62 | 3.45 | +0.95 | 484 |
| 20261225/23 | 15 | 22 | 2.31 | 7.93 | 10.24 | 8.83 | +0.06 | 581 |
| 20261226/00 | 17 | 22 | 3.80 | -4.59 | -0.79 | -2.82 | -1.81 | 563 |
| 20261226/01 | 17 | 31 | 5.71 | 4.54 | 10.24 | 7.67 | +0.11 | 414 |
| 20261226/02 | 16 | 30 | 7.15 | -1.70 | 5.46 | 1.70 | +0.43 | 497 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| McEntee's Republican nomination odds hit 12% by March 31? | 3.48 | -31.00 | -27.52 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.65 | -28.28 | -24.64 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.48 | -23.50 | -20.02 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.76 | -28.65 | -17.89 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 3.20 | -20.66 | -17.46 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.36 | -28.59 | -16.23 |
| Will Doumbe win by KO/TKO/DQ? | 12.42 | -27.28 | -14.86 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.05 | -28.99 | -13.95 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 3.27 | 14.40 | 17.67 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 7.11 | 11.22 | 18.33 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 28.69 | -7.26 | 21.43 |
| Will 4 Jensen Huang affairs be reported by December 31? | 18.08 | 21.22 | 39.31 |
| O/U 7.5 Rounds | 27.52 | 17.40 | 44.92 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 28.27 | 29.41 | 57.68 |
| Will Trump veto the chip export bill? | 32.18 | 32.96 | 65.14 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |