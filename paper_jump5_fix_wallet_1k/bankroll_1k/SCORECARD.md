# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 39 (34.1 h of data).
- **Reward:** $165.83 (pessimistic $71.62, optimistic $235.43).
- **Fill PnL** (marked to mid): $-46.85 on 362 fills, $7,726 traded.
- **Net:** $118.98, pessimistic $24.77. That is about $84 per day (pessimistic $17).
- **Hours with a positive net:** 22 of 39.

- **Open inventory now:** $318.69 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $110.84, pessimistic $16.63. Inventory at liquidation $310.55 against $318.69 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +11.90% (pessimistic +2.48%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.8 h of data).
- **Reward:** $106.71 (pessimistic $43.89, optimistic $155.00).
- **Fill PnL** (marked to mid): $-58.15 on 220 fills, $5,074 traded.
- **Net:** $48.57, pessimistic $-14.25. That is about $53 per day (pessimistic $-16).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.45 | -3.87 | 2.58 | -0.54 | -2.05 | 79 |
| 20261220/23 | 8 | 1 | 2.06 | -4.62 | -2.56 | -3.62 | -1.50 | 77 |
| 20261220/23 | 10 | 21 | 8.26 | -6.55 | 1.71 | -1.42 | -0.88 | 277 |
| 20261221/00 | 8 | 17 | 7.56 | 41.08 | 48.64 | 43.97 | +0.45 | 179 |
| 20261221/01 | 9 | 25 | 6.47 | 8.21 | 14.68 | 10.84 | +0.10 | 323 |
| 20261221/02 | 8 | 9 | 2.54 | 10.96 | 13.50 | 11.88 | -0.64 | 330 |
| 20261221/03 | 9 | 1 | 2.77 | -0.59 | 2.18 | 0.65 | +1.00 | 403 |
| 20261221/04 | 8 | 5 | 2.55 | -3.68 | -1.13 | -2.48 | -4.25 | 340 |
| 20261221/04 | 9 | 3 | 1.48 | -0.78 | 0.69 | -0.13 | -0.49 | 395 |
| 20261221/05 | 9 | 9 | 5.22 | -7.91 | -2.69 | -5.53 | -1.34 | 444 |
| 20261221/06 | 8 | 18 | 3.75 | -10.09 | -6.33 | -8.39 | -4.29 | 516 |
| 20261221/07 | 8 | 5 | 2.63 | -8.93 | -6.31 | -7.75 | -3.92 | 502 |
| 20261221/08 | 9 | 15 | 3.21 | -2.15 | 1.06 | -0.58 | -2.47 | 573 |
| 20261221/09 | 8 | 4 | 3.82 | 0.85 | 4.68 | 2.62 | +0.66 | 549 |
| 20261221/10 | 5 | 0 | 0.34 | -0.63 | -0.29 | -0.48 | +nan | 549 |
| 20261221/10 | 8 | 10 | 3.11 | -9.47 | -6.36 | -8.09 | -1.54 | 622 |
| 20261221/11 | 6 | 4 | 2.36 | 3.78 | 6.14 | 4.84 | +0.05 | 360 |
| 20261221/12 | 9 | 4 | 2.77 | -1.89 | 0.89 | -0.76 | -0.12 | 366 |
| 20261221/13 | 8 | 10 | 4.50 | 0.06 | 4.56 | 1.99 | -3.58 | 317 |
| 20261221/14 | 8 | 10 | 4.40 | -8.09 | -3.69 | -6.35 | -1.79 | 465 |
| 20261221/15 | 8 | 4 | 3.33 | -6.47 | -3.14 | -5.07 | -5.23 | 410 |
| 20261221/15 | 8 | 0 | 1.57 | -0.13 | 1.44 | 0.50 | +nan | 410 |
| 20261221/16 | 10 | 10 | 4.76 | -13.45 | -8.68 | -11.37 | -2.71 | 403 |
| 20261221/17 | 10 | 0 | 5.24 | -8.21 | -2.97 | -6.00 | +nan | 395 |
| 20261221/18 | 11 | 2 | 3.42 | 4.59 | 8.01 | 5.96 | +1.48 | 284 |
| 20261221/19 | 11 | 10 | 3.27 | -12.43 | -9.15 | -11.02 | -3.62 | 433 |
| 20261221/20 | 9 | 15 | 5.73 | 9.58 | 15.31 | 11.94 | -0.91 | 359 |
| 20261221/23 | 10 | 3 | 6.00 | 29.67 | 35.67 | 31.87 | +0.12 | 270 |
| 20261222/00 | 9 | 8 | 4.68 | -12.76 | -8.08 | -10.94 | -0.02 | 301 |
| 20261222/01 | 10 | 11 | 5.32 | 0.00 | 5.32 | 2.11 | -1.61 | 305 |
| 20261222/02 | 11 | 9 | 4.97 | 9.24 | 14.21 | 11.29 | -0.00 | 363 |
| 20261222/03 | 11 | 6 | 5.62 | -0.48 | 5.13 | 2.15 | +0.93 | 366 |
| 20261222/04 | 10 | 27 | 3.80 | -11.55 | -7.75 | -10.26 | -1.07 | 492 |
| 20261222/04 | 10 | 5 | 2.19 | 10.51 | 12.70 | 11.42 | +0.35 | 389 |
| 20261222/05 | 10 | 32 | 5.64 | -38.09 | -32.44 | -35.71 | -3.15 | 279 |
| 20261222/06 | 12 | 18 | 9.29 | 0.71 | 10.01 | 4.82 | +0.24 | 373 |
| 20261222/07 | 11 | 6 | 6.12 | -10.30 | -4.18 | -7.81 | -2.53 | 377 |
| 20261222/08 | 12 | 11 | 5.41 | -18.17 | -12.75 | -16.06 | -0.42 | 490 |
| 20261222/09 | 9 | 5 | 3.18 | 25.18 | 28.36 | 26.30 | -1.35 | 319 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.41 | -14.14 | -9.73 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.19 | -13.74 | -9.55 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 3.82 | -12.24 | -8.42 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 6.60 | -10.57 | -3.96 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.47 | -3.60 | -3.13 |
| US x Iran effective ceasefire continues through December 25, 2026? | 1.90 | -4.77 | -2.87 |
| Will Annalisa represent Italy at Eurovision 2027? | 1.86 | -4.35 | -2.49 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 19.42 | -15.31 | 4.11 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.93 | 2.33 | 4.26 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.89 | 0.80 | 4.69 |
| Liu Guoliang purged by March 31, 2027? | 3.32 | 5.74 | 9.06 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 20.38 | -8.87 | 11.52 |
| Will 4 Jensen Huang affairs be reported by December 31? | 3.86 | 11.89 | 15.75 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 14.31 | 10.58 | 24.89 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |