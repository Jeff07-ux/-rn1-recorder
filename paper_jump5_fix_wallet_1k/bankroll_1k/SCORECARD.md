# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 186 (160.3 h of data).
- **Reward:** $697.45 (pessimistic $291.63, optimistic $988.10).
- **Fill PnL** (marked to mid): $-397.76 on 1,788 fills, $34,565 traded.
- **Net:** $299.68, pessimistic $-106.13. That is about $45 per day (pessimistic $-16).
- **Hours with a positive net:** 109 of 186.

- **Open inventory now:** $248.51 across 22 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $290.73, pessimistic $-115.08. Inventory at liquidation $239.56 against $248.51 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +29.97% (pessimistic -10.61%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $92.16 (pessimistic $37.58, optimistic $122.14).
- **Fill PnL** (marked to mid): $20.96 on 423 fills, $7,283 traded.
- **Net:** $113.13, pessimistic $58.55. That is about $128 per day (pessimistic $66).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/06 | 23 | 12 | 4.17 | -0.05 | 4.12 | 1.54 | +0.60 | 444 |
| 20261226/07 | 21 | 38 | 5.43 | -20.69 | -15.26 | -18.42 | -2.33 | 456 |
| 20261226/08 | 22 | 13 | 2.23 | 3.41 | 5.63 | 4.27 | -1.79 | 324 |
| 20261226/09 | 21 | 11 | 2.94 | 2.38 | 5.32 | 3.54 | -0.27 | 328 |
| 20261226/09 | 22 | 4 | 1.04 | 4.36 | 5.39 | 4.74 | -0.31 | 341 |
| 20261226/10 | 22 | 6 | 3.76 | -8.22 | -4.46 | -6.69 | -0.67 | 374 |
| 20261226/11 | 23 | 5 | 3.12 | 4.61 | 7.73 | 5.77 | +0.80 | 345 |
| 20261226/12 | 24 | 6 | 2.59 | 0.31 | 2.90 | 1.32 | +1.18 | 359 |
| 20261226/13 | 24 | 12 | 3.63 | -0.16 | 3.47 | 1.33 | -1.07 | 462 |
| 20261226/14 | 22 | 13 | 3.02 | 3.11 | 6.13 | 4.22 | +0.80 | 491 |
| 20261226/15 | 22 | 0 | 0.57 | -4.00 | -3.43 | -3.78 | +nan | 487 |
| 20261226/15 | 22 | 3 | 2.58 | 1.11 | 3.69 | 2.19 | -0.60 | 512 |
| 20261226/16 | 22 | 13 | 2.11 | 12.00 | 14.11 | 12.92 | -1.41 | 508 |
| 20261226/17 | 23 | 19 | 4.41 | 7.58 | 12.00 | 9.48 | -0.62 | 399 |
| 20261226/18 | 24 | 6 | 1.98 | -13.90 | -11.91 | -13.18 | -1.33 | 411 |
| 20261226/19 | 23 | 18 | 2.30 | 7.13 | 9.43 | 8.07 | +0.15 | 499 |
| 20261226/20 | 22 | 2 | 1.16 | -1.32 | -0.16 | -0.84 | +0.23 | 533 |
| 20261226/23 | 23 | 18 | 1.51 | -7.63 | -6.12 | -7.10 | -0.20 | 552 |
| 20261227/00 | 24 | 11 | 2.46 | -10.89 | -8.43 | -10.11 | -0.57 | 277 |
| 20261227/01 | 24 | 1 | 2.60 | 6.40 | 9.00 | 7.07 | +0.50 | 289 |
| 20261227/02 | 26 | 8 | 2.56 | 4.66 | 7.22 | 5.79 | -1.48 | 257 |
| 20261227/03 | 24 | 4 | 3.18 | 0.19 | 3.37 | 1.17 | -0.77 | 279 |
| 20261227/04 | 25 | 3 | 1.39 | -3.36 | -1.97 | -2.85 | -5.12 | 248 |
| 20261227/04 | 25 | 1 | 0.86 | 0.27 | 1.13 | 0.60 | +0.50 | 244 |
| 20261227/05 | 23 | 5 | 1.81 | -2.35 | -0.54 | -1.68 | -0.91 | 244 |
| 20261227/06 | 26 | 7 | 2.72 | -4.23 | -1.50 | -3.36 | -0.05 | 319 |
| 20261227/07 | 26 | 5 | 3.54 | 0.75 | 4.29 | 2.23 | +0.15 | 407 |
| 20261227/08 | 25 | 6 | 3.69 | -10.07 | -6.38 | -8.60 | -2.13 | 366 |
| 20261227/09 | 25 | 5 | 3.71 | 8.68 | 12.39 | 10.21 | +0.14 | 367 |
| 20261227/09 | 24 | 0 | 0.13 | -0.03 | 0.11 | 0.03 | +nan | 367 |
| 20261227/10 | 0 | 0 | 0.00 | -0.00 | -0.00 | -0.00 | +nan | 367 |
| 20261227/10 | 24 | 20 | 3.86 | -14.88 | -11.02 | -13.16 | +0.04 | 440 |
| 20261227/11 | 23 | 22 | 3.69 | 10.01 | 13.70 | 11.49 | -1.36 | 414 |
| 20261227/12 | 23 | 21 | 4.60 | 10.44 | 15.05 | 12.22 | +0.62 | 403 |
| 20261227/13 | 25 | 25 | 5.19 | 11.05 | 16.23 | 12.75 | +0.87 | 485 |
| 20261227/14 | 25 | 25 | 5.49 | 0.07 | 5.56 | 2.14 | +0.93 | 588 |
| 20261227/15 | 23 | 17 | 5.12 | -4.63 | 0.49 | -2.41 | +1.39 | 427 |
| 20261227/15 | 24 | 19 | 3.12 | -24.04 | -20.92 | -22.71 | -0.65 | 502 |
| 20261227/16 | 24 | 65 | 9.56 | 20.07 | 29.63 | 25.05 | -0.25 | 361 |
| 20261227/17 | 26 | 30 | 9.86 | 18.82 | 28.69 | 22.96 | -0.84 | 347 |
| 20261227/18 | 25 | 43 | 7.09 | -1.02 | 6.06 | 2.17 | +0.51 | 322 |
| 20261227/19 | 25 | 25 | 2.78 | -3.21 | -0.42 | -2.12 | -1.39 | 322 |
| 20261227/20 | 26 | 13 | 3.14 | 3.40 | 6.55 | 4.58 | -0.99 | 374 |
| 20261227/20 | 24 | 2 | 0.72 | 5.10 | 5.82 | 5.39 | +0.79 | 340 |
| 20261227/21 | 27 | 6 | 2.37 | -1.05 | 1.32 | -0.16 | -0.22 | 291 |
| 20261227/22 | 28 | 11 | 3.80 | -6.29 | -2.48 | -5.08 | -1.77 | 372 |
| 20261227/23 | 25 | 10 | 3.25 | 5.07 | 8.32 | 6.24 | -1.80 | 409 |
| 20261228/00 | 23 | 41 | 2.90 | -0.71 | 2.20 | 0.37 | -0.59 | 249 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 1.23 | -35.88 | -34.65 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 12.87 | -46.86 | -33.99 |
| Will the Houthis successfully target shipping by December 31, 2026? | 3.93 | -28.28 | -24.35 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.57 | -31.68 | -24.11 |
| Will Ognjen Pribićević be the next Serbian Minister of Foreign Affairs? | 3.42 | -23.50 | -20.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 8.09 | -25.64 | -17.55 |
| Will SpaceX have between 100-119 launches in 2027? | 0.83 | -16.50 | -15.67 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.52 | -19.93 | -15.41 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 39.28 | -14.63 | 24.65 |
| O/U 7.5 Rounds | 28.06 | 17.40 | 45.47 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 13.26 | 34.07 | 47.34 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.31 | 31.22 | 49.53 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 56.93 | -6.25 | 50.68 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 33.72 | 17.36 | 51.08 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.95 | 52.63 | 72.57 |