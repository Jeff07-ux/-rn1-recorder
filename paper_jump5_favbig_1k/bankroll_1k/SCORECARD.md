# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 97 (83.3 h of data).
- **Reward:** $399.44 (pessimistic $172.19, optimistic $564.09).
- **Fill PnL** (marked to mid): $-246.03 on 788 fills, $14,778 traded.
- **Net:** $153.41, pessimistic $-73.84. That is about $44 per day (pessimistic $-21).
- **Hours with a positive net:** 54 of 97.

- **Open inventory now:** $272.73 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $142.82, pessimistic $-84.43. Inventory at liquidation $262.14 against $272.73 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +15.34% (pessimistic -7.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.1 h of data).
- **Reward:** $84.62 (pessimistic $37.88, optimistic $111.78).
- **Fill PnL** (marked to mid): $-58.60 on 145 fills, $2,563 traded.
- **Net:** $26.01, pessimistic $-20.73. That is about $31 per day (pessimistic $-25).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/21 | 17 | 15 | 5.63 | 2.31 | 7.94 | 4.66 | -0.98 | 384 |
| 20261222/22 | 15 | 11 | 6.82 | 7.04 | 13.87 | 8.65 | -0.87 | 395 |
| 20261222/23 | 17 | 11 | 4.92 | 30.68 | 35.60 | 32.75 | -3.51 | 448 |
| 20261223/00 | 16 | 4 | 3.27 | -19.47 | -16.20 | -18.05 | +0.91 | 428 |
| 20261223/01 | 16 | 7 | 4.46 | -9.83 | -5.37 | -8.09 | -1.69 | 411 |
| 20261223/02 | 15 | 1 | 3.71 | -6.85 | -3.14 | -5.34 | +0.00 | 403 |
| 20261223/03 | 14 | 0 | 1.35 | -2.20 | -0.85 | -1.65 | +nan | 401 |
| 20261223/04 | 13 | 5 | 4.17 | -8.34 | -4.16 | -6.82 | -2.38 | 344 |
| 20261223/05 | 14 | 5 | 5.59 | -33.20 | -27.61 | -30.85 | -0.79 | 328 |
| 20261223/06 | 17 | 18 | 7.52 | 17.76 | 25.28 | 20.78 | -2.69 | 289 |
| 20261223/07 | 14 | 7 | 6.49 | 3.12 | 9.62 | 5.71 | +1.18 | 309 |
| 20261223/08 | 13 | 5 | 7.33 | -5.56 | 1.78 | -2.13 | +0.65 | 259 |
| 20261223/09 | 14 | 4 | 1.33 | -1.68 | -0.35 | -1.12 | -1.05 | 308 |
| 20261223/09 | 14 | 8 | 5.22 | -46.68 | -41.46 | -44.47 | -0.30 | 443 |
| 20261223/10 | 15 | 9 | 4.33 | -6.10 | -1.78 | -4.30 | -1.85 | 481 |
| 20261223/11 | 15 | 13 | 5.49 | -10.88 | -5.40 | -8.33 | -0.28 | 520 |
| 20261223/12 | 15 | 16 | 6.50 | 11.87 | 18.37 | 14.67 | -1.76 | 431 |
| 20261223/13 | 14 | 12 | 4.82 | -7.25 | -2.44 | -5.31 | -11.22 | 510 |
| 20261223/14 | 12 | 8 | 2.88 | -24.03 | -21.16 | -22.80 | -0.55 | 471 |
| 20261223/14 | 15 | 11 | 2.80 | 5.40 | 8.20 | 6.77 | +0.73 | 381 |
| 20261223/15 | 15 | 12 | 6.78 | -39.53 | -32.75 | -36.28 | -4.42 | 290 |
| 20261223/16 | 17 | 16 | 5.93 | 6.57 | 12.50 | 9.95 | -2.72 | 341 |
| 20261223/17 | 17 | 4 | 7.23 | 2.30 | 9.54 | 6.13 | -2.59 | 314 |
| 20261223/18 | 16 | 4 | 4.47 | -1.28 | 3.18 | 0.70 | +1.31 | 298 |
| 20261223/19 | 16 | 7 | 4.98 | -0.95 | 4.03 | 1.41 | -2.43 | 282 |
| 20261223/19 | 16 | 0 | 0.16 | 0.00 | 0.16 | 0.08 | +nan | 282 |
| 20261223/20 | 18 | 5 | 3.70 | -1.21 | 2.49 | 0.35 | -3.21 | 363 |
| 20261223/21 | 19 | 7 | 6.70 | -17.55 | -10.84 | -14.33 | -2.35 | 318 |
| 20261223/22 | 16 | 13 | 5.63 | 0.25 | 5.87 | 2.54 | +0.09 | 320 |
| 20261223/23 | 16 | 3 | 5.99 | 30.05 | 36.04 | 32.62 | -1.92 | 347 |
| 20261224/00 | 16 | 6 | 5.51 | -11.88 | -6.36 | -9.31 | -1.58 | 326 |
| 20261224/01 | 15 | 1 | 1.84 | 7.77 | 9.61 | 8.62 | +0.50 | 367 |
| 20261224/01 | 16 | 1 | 3.09 | -6.45 | -3.36 | -5.25 | -4.00 | 412 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 3.65 | -28.28 | -24.64 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.48 | -23.50 | -20.02 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.76 | -28.65 | -17.89 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.36 | -28.60 | -16.24 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.05 | -28.99 | -13.95 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.99 | -13.00 | -11.01 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 13.48 | -22.83 | -9.35 |
| Will PPI YoY be 5.2% or less in December? | 2.24 | -9.50 | -7.26 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 1.46 | 12.39 | 13.85 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 3.27 | 14.40 | 17.67 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 28.69 | -7.26 | 21.43 |
| O/U 7.5 Rounds | 27.39 | -5.23 | 22.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 14.65 | 28.85 | 43.50 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 23.81 | 24.23 | 48.03 |
| Will Trump veto the chip export bill? | 31.76 | 25.95 | 57.70 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |