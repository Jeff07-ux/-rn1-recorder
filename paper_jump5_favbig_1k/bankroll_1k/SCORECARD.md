# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 70 (60.2 h of data).
- **Reward:** $297.20 (pessimistic $125.13, optimistic $427.80).
- **Fill PnL** (marked to mid): $-195.02 on 619 fills, $11,956 traded.
- **Net:** $102.18, pessimistic $-69.89. That is about $41 per day (pessimistic $-28).
- **Hours with a positive net:** 36 of 70.

- **Open inventory now:** $290.39 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $85.65, pessimistic $-86.42. Inventory at liquidation $273.86 against $290.39 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +10.22% (pessimistic -6.99%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $114.41 (pessimistic $47.27, optimistic $165.86).
- **Fill PnL** (marked to mid): $-139.61 on 202 fills, $3,596 traded.
- **Net:** $-25.19, pessimistic $-92.34. That is about $-30 per day (pessimistic $-111).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/20 | 8 | 13 | 4.22 | 10.56 | 14.78 | 12.23 | -0.97 | 503 |
| 20261221/23 | 7 | 1 | 2.48 | 40.13 | 42.61 | 41.05 | +0.50 | 407 |
| 20261222/00 | 8 | 7 | 3.14 | -5.74 | -2.60 | -4.57 | -0.03 | 254 |
| 20261222/01 | 10 | 10 | 4.28 | -5.58 | -1.30 | -3.97 | -1.97 | 317 |
| 20261222/02 | 10 | 6 | 3.97 | 4.62 | 8.58 | 6.20 | -0.56 | 326 |
| 20261222/03 | 10 | 5 | 5.10 | -5.92 | -0.82 | -3.48 | -0.90 | 279 |
| 20261222/04 | 10 | 12 | 3.87 | -7.93 | -4.07 | -6.62 | -2.12 | 472 |
| 20261222/04 | 8 | 4 | 1.49 | 13.66 | 15.15 | 14.29 | +0.29 | 363 |
| 20261222/05 | 9 | 30 | 4.31 | -50.51 | -46.20 | -48.75 | -3.30 | 235 |
| 20261222/06 | 10 | 11 | 6.14 | -2.11 | 4.03 | 0.91 | +0.76 | 276 |
| 20261222/07 | 10 | 4 | 5.11 | -5.44 | -0.33 | -3.57 | -1.17 | 245 |
| 20261222/08 | 12 | 8 | 5.13 | -1.97 | 3.17 | -0.24 | +0.03 | 279 |
| 20261222/09 | 10 | 1 | 3.17 | 0.77 | 3.94 | 1.96 | +0.50 | 345 |
| 20261222/10 | 9 | 1 | 1.21 | -3.07 | -1.86 | -2.53 | -1.00 | 384 |
| 20261222/10 | 10 | 8 | 4.44 | -20.93 | -16.49 | -19.09 | -3.17 | 463 |
| 20261222/11 | 8 | 13 | 2.36 | 1.63 | 3.99 | 2.55 | -0.60 | 370 |
| 20261222/12 | 13 | 5 | 7.16 | 7.00 | 14.17 | 10.12 | -1.95 | 425 |
| 20261222/13 | 9 | 13 | 7.23 | -21.05 | -13.82 | -17.58 | +0.10 | 470 |
| 20261222/14 | 12 | 13 | 6.19 | 19.66 | 25.85 | 22.58 | +1.18 | 441 |
| 20261222/15 | 11 | 0 | 6.21 | -10.71 | -4.50 | -8.08 | +nan | 430 |
| 20261222/15 | 9 | 7 | 3.35 | -17.86 | -14.51 | -16.59 | -3.06 | 555 |
| 20261222/16 | 11 | 34 | 3.35 | 25.89 | 29.24 | 27.35 | -0.90 | 346 |
| 20261222/17 | 13 | 26 | 9.05 | 9.12 | 18.16 | 13.51 | -0.30 | 289 |
| 20261222/18 | 16 | 7 | 6.53 | -11.31 | -4.78 | -8.48 | -2.42 | 305 |
| 20261222/19 | 16 | 16 | 7.15 | 5.85 | 13.00 | 8.80 | -2.65 | 213 |
| 20261222/20 | 16 | 2 | 5.74 | 0.05 | 5.79 | 2.44 | +0.47 | 204 |
| 20261222/20 | 17 | 2 | 0.11 | -2.08 | -1.97 | -2.03 | -3.00 | 207 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.30 | -34.87 | -22.57 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.05 | -28.99 | -13.95 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.19 | -17.15 | -11.96 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.99 | -13.00 | -11.01 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 13.48 | -22.83 | -9.35 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 8.02 | -16.20 | -8.18 |
| Will Annalisa represent Italy at Eurovision 2027? | 1.50 | -6.75 | -5.25 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.18 | -6.60 | -4.42 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.62 | 1.84 | 9.46 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 5.82 | 3.91 | 9.73 |
| O/U 7.5 Rounds | 17.01 | -2.98 | 14.03 |
| Will 4 Jensen Huang affairs be reported by December 31? | 10.70 | 5.28 | 15.98 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 3.27 | 14.40 | 17.67 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 28.69 | -7.26 | 21.43 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 19.11 | 17.29 | 36.40 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |