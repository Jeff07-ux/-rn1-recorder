# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 52 (45.2 h of data).
- **Reward:** $213.16 (pessimistic $89.29, optimistic $303.65).
- **Fill PnL** (marked to mid): $-11.55 on 474 fills, $9,768 traded.
- **Net:** $201.60, pessimistic $77.73. That is about $107 per day (pessimistic $41).
- **Hours with a positive net:** 31 of 52.

- **Open inventory now:** $448.46 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $142.08, pessimistic $18.21. Inventory at liquidation $388.94 against $448.46 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +20.16% (pessimistic +7.77%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 17 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $116.65 (pessimistic $48.28, optimistic $166.17).
- **Fill PnL** (marked to mid): $-31.28 on 254 fills, $5,478 traded.
- **Net:** $85.37, pessimistic $17.00. That is about $101 per day (pessimistic $20).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/04 | 11 | 3 | 1.56 | 0.32 | 1.88 | 0.98 | -0.49 | 163 |
| 20261221/05 | 10 | 15 | 5.54 | -15.38 | -9.84 | -12.89 | -1.83 | 179 |
| 20261221/06 | 9 | 18 | 4.26 | -15.24 | -10.97 | -13.29 | -5.64 | 431 |
| 20261221/07 | 9 | 8 | 3.09 | -4.34 | -1.25 | -2.97 | -3.41 | 396 |
| 20261221/08 | 9 | 14 | 4.42 | 3.30 | 7.72 | 5.52 | -3.21 | 529 |
| 20261221/09 | 8 | 4 | 4.26 | 2.34 | 6.60 | 4.32 | +0.66 | 506 |
| 20261221/10 | 4 | 0 | 0.29 | 1.71 | 2.00 | 1.85 | +nan | 508 |
| 20261221/10 | 8 | 10 | 3.06 | -2.98 | 0.08 | -1.63 | -1.54 | 532 |
| 20261221/11 | 7 | 2 | 2.13 | 8.61 | 10.74 | 9.56 | -0.00 | 340 |
| 20261221/12 | 9 | 4 | 2.17 | 2.93 | 5.10 | 3.82 | -0.12 | 251 |
| 20261221/13 | 9 | 4 | 3.36 | -5.55 | -2.19 | -4.14 | -1.34 | 295 |
| 20261221/14 | 9 | 10 | 4.20 | -9.37 | -5.17 | -7.74 | -1.79 | 443 |
| 20261221/15 | 9 | 3 | 2.95 | -4.33 | -1.38 | -3.16 | -10.00 | 412 |
| 20261221/15 | 8 | 0 | 1.57 | 0.10 | 1.67 | 0.72 | +nan | 412 |
| 20261221/16 | 9 | 10 | 4.19 | -17.99 | -13.80 | -16.17 | -2.71 | 387 |
| 20261221/17 | 10 | 2 | 5.01 | -18.47 | -13.46 | -16.42 | -20.83 | 412 |
| 20261221/18 | 10 | 4 | 2.77 | 9.81 | 12.58 | 10.91 | +2.25 | 439 |
| 20261221/19 | 9 | 16 | 2.92 | 29.36 | 32.27 | 30.64 | -2.52 | 564 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.05 | -29.00 | -13.95 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.93 | -17.15 | -13.22 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.99 | -13.00 | -11.01 |
| Will Annalisa represent Italy at Eurovision 2027? | 1.50 | -6.75 | -5.25 |
| Italy Election: PD & M5S Run in Same Coalition? | 2.18 | -6.60 | -4.42 |
| Liu Guoliang purged by June 30, 2027? | 2.63 | -5.00 | -2.37 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 5.76 | -7.68 | -1.92 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 6.33 | -8.21 | -1.89 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 10.64 | 2.87 | 13.50 |
| Will 4 Jensen Huang affairs be reported by December 31? | 8.45 | 5.58 | 14.03 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 5.36 | 9.70 | 15.05 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.32 | 10.03 | 16.35 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 3.27 | 14.40 | 17.67 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 28.69 | -7.26 | 21.43 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 16.33 | 15.78 | 32.11 |
| Will Spider-Man die in Avengers: Doomsday? | 5.25 | 64.31 | 69.56 |