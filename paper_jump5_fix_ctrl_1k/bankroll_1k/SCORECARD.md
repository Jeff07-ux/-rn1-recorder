# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 42 (36.2 h of data).
- **Reward:** $178.63 (pessimistic $77.42, optimistic $254.15).
- **Fill PnL** (marked to mid): $-43.69 on 367 fills, $7,875 traded.
- **Net:** $134.94, pessimistic $33.73. That is about $89 per day (pessimistic $22).
- **Hours with a positive net:** 25 of 42.

- **Open inventory now:** $300.91 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $126.37, pessimistic $25.16. Inventory at liquidation $292.34 against $300.91 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +13.49% (pessimistic +3.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $104.35 (pessimistic $42.45, optimistic $152.84).
- **Fill PnL** (marked to mid): $-52.18 on 184 fills, $4,611 traded.
- **Net:** $52.17, pessimistic $-9.73. That is about $60 per day (pessimistic $-11).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.49 | -3.87 | 2.62 | -0.52 | -2.05 | 79 |
| 20261220/23 | 8 | 1 | 2.06 | -4.62 | -2.56 | -3.62 | -1.50 | 77 |
| 20261220/23 | 10 | 24 | 8.37 | -4.15 | 4.23 | 1.05 | -1.18 | 301 |
| 20261221/00 | 8 | 17 | 8.42 | 44.20 | 52.62 | 47.72 | +0.45 | 208 |
| 20261221/01 | 8 | 31 | 5.76 | 8.21 | 13.98 | 10.66 | +0.33 | 241 |
| 20261221/02 | 9 | 9 | 3.04 | 4.88 | 7.93 | 5.98 | -0.64 | 207 |
| 20261221/03 | 10 | 1 | 3.14 | 4.14 | 7.28 | 5.54 | +1.00 | 271 |
| 20261221/04 | 10 | 6 | 3.49 | -11.39 | -7.90 | -9.73 | -4.67 | 243 |
| 20261221/04 | 10 | 3 | 1.78 | 0.89 | 2.67 | 1.67 | -0.49 | 300 |
| 20261221/05 | 10 | 17 | 5.90 | -13.20 | -7.30 | -10.53 | -1.91 | 350 |
| 20261221/06 | 9 | 21 | 4.23 | -5.20 | -0.97 | -3.24 | -3.80 | 434 |
| 20261221/07 | 8 | 8 | 2.98 | -6.13 | -3.15 | -4.75 | -3.41 | 447 |
| 20261221/08 | 10 | 14 | 4.91 | -3.38 | 1.53 | -0.91 | -3.21 | 569 |
| 20261221/09 | 9 | 4 | 4.87 | -0.95 | 3.92 | 1.33 | +0.66 | 543 |
| 20261221/10 | 6 | 0 | 0.33 | -0.73 | -0.40 | -0.60 | +nan | 542 |
| 20261221/10 | 9 | 11 | 3.15 | -1.19 | 1.96 | 0.17 | -1.27 | 604 |
| 20261221/11 | 7 | 4 | 2.51 | 2.74 | 5.24 | 3.84 | +0.05 | 357 |
| 20261221/12 | 10 | 3 | 2.83 | -1.76 | 1.07 | -0.62 | +0.02 | 311 |
| 20261221/13 | 9 | 10 | 4.56 | 3.37 | 7.93 | 5.30 | -3.58 | 356 |
| 20261221/14 | 9 | 9 | 4.42 | -7.25 | -2.83 | -5.52 | -1.79 | 505 |
| 20261221/15 | 8 | 4 | 3.35 | -5.04 | -1.69 | -3.63 | -5.23 | 477 |
| 20261221/15 | 9 | 0 | 1.63 | -0.53 | 1.10 | 0.13 | +nan | 476 |
| 20261221/16 | 11 | 10 | 4.60 | -21.84 | -17.24 | -19.89 | -2.71 | 399 |
| 20261221/17 | 12 | 2 | 5.16 | -22.12 | -16.96 | -19.96 | -20.83 | 421 |
| 20261221/18 | 11 | 4 | 4.02 | 14.25 | 18.27 | 15.92 | +2.25 | 280 |
| 20261221/19 | 12 | 11 | 3.09 | 5.31 | 8.40 | 6.64 | +1.05 | 471 |
| 20261221/20 | 10 | 15 | 4.93 | 9.35 | 14.29 | 11.32 | -0.91 | 416 |
| 20261221/23 | 10 | 3 | 5.32 | 25.79 | 31.11 | 27.73 | +0.12 | 323 |
| 20261222/00 | 9 | 3 | 3.98 | -9.24 | -5.25 | -7.66 | -0.08 | 284 |
| 20261222/01 | 11 | 10 | 4.97 | -3.24 | 1.74 | -1.30 | -1.97 | 300 |
| 20261222/02 | 11 | 9 | 4.45 | 8.23 | 12.68 | 10.05 | -0.00 | 357 |
| 20261222/03 | 11 | 6 | 5.90 | 0.83 | 6.73 | 3.65 | +0.93 | 332 |
| 20261222/04 | 10 | 7 | 4.35 | -8.47 | -4.12 | -6.97 | -3.53 | 468 |
| 20261222/04 | 8 | 4 | 1.80 | 19.40 | 21.20 | 20.16 | +0.29 | 365 |
| 20261222/05 | 10 | 33 | 5.38 | -43.74 | -38.37 | -41.49 | -3.04 | 255 |
| 20261222/06 | 11 | 18 | 9.26 | 0.67 | 9.93 | 4.83 | +0.24 | 365 |
| 20261222/07 | 10 | 3 | 4.88 | -19.47 | -14.59 | -17.58 | -1.50 | 381 |
| 20261222/08 | 12 | 9 | 5.07 | -15.05 | -9.98 | -13.11 | -2.45 | 449 |
| 20261222/09 | 9 | 5 | 3.59 | 26.15 | 29.74 | 27.41 | -1.45 | 308 |
| 20261222/10 | 10 | 3 | 1.01 | -1.07 | -0.06 | -0.64 | -0.12 | 435 |
| 20261222/10 | 10 | 4 | 4.09 | -11.15 | -7.06 | -9.58 | -0.52 | 467 |
| 20261222/11 | 7 | 2 | 4.56 | 2.67 | 7.23 | 4.45 | -3.10 | 301 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.39 | -14.74 | -10.36 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 4.35 | -13.00 | -8.65 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.37 | -4.55 | -4.18 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 5.30 | -8.45 | -3.15 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.60 | -3.60 | -3.00 |
| Will Annalisa represent Italy at Eurovision 2027? | 1.38 | -4.35 | -2.97 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 5.29 | -7.68 | -2.38 |
| Liu Guoliang purged by June 30, 2027? | 2.85 | -5.00 | -2.15 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.83 | -17.79 | 4.05 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.91 | 2.31 | 4.22 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.98 | 0.80 | 4.78 |
| Liu Guoliang purged by March 31, 2027? | 2.86 | 5.20 | 8.06 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 21.76 | -13.38 | 8.38 |
| Will 4 Jensen Huang affairs be reported by December 31? | 4.77 | 7.88 | 12.65 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 16.66 | 8.28 | 24.93 |
| Will Spider-Man die in Avengers: Doomsday? | 13.45 | 78.36 | 91.82 |