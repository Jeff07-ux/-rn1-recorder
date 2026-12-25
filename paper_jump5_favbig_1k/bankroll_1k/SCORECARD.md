# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 111 (95.4 h of data).
- **Reward:** $432.93 (pessimistic $185.23, optimistic $610.46).
- **Fill PnL** (marked to mid): $-279.03 on 871 fills, $16,317 traded.
- **Net:** $153.89, pessimistic $-93.80. That is about $39 per day (pessimistic $-24).
- **Hours with a positive net:** 62 of 111.

- **Open inventory now:** $315.67 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $147.80, pessimistic $-99.89. Inventory at liquidation $309.58 against $315.67 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +15.39% (pessimistic -9.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $62.37 (pessimistic $25.84, optimistic $82.63).
- **Fill PnL** (marked to mid): $-98.19 on 158 fills, $2,986 traded.
- **Net:** $-35.81, pessimistic $-72.34. That is about $-42 per day (pessimistic $-86).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 3.65 | -28.28 | -24.64 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 1.88 | -24.96 | -23.08 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.48 | -23.50 | -20.02 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.76 | -28.65 | -17.89 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.36 | -28.59 | -16.23 |
| Will Doumbe win by KO/TKO/DQ? | 12.42 | -27.28 | -14.86 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.05 | -28.99 | -13.95 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.99 | -13.00 | -11.01 |
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 3.87 | 10.47 | 14.35 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 3.27 | 14.40 | 17.67 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 28.69 | -7.26 | 21.43 |
| Will 4 Jensen Huang affairs be reported by December 31? | 16.65 | 26.91 | 43.56 |
| O/U 7.5 Rounds | 27.52 | 17.40 | 44.92 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 25.67 | 21.85 | 47.52 |
| Will Trump veto the chip export bill? | 32.18 | 32.96 | 65.14 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |