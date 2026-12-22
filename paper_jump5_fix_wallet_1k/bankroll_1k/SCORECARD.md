# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 34 (29.1 h of data).
- **Reward:** $136.17 (pessimistic $59.44, optimistic $192.53).
- **Fill PnL** (marked to mid): $-6.19 on 290 fills, $5,662 traded.
- **Net:** $129.99, pessimistic $53.25. That is about $107 per day (pessimistic $44).
- **Hours with a positive net:** 20 of 34.

- **Open inventory now:** $388.56 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $115.39, pessimistic $38.65. Inventory at liquidation $373.96 against $388.56 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +13.00% (pessimistic +5.32%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $90.82 (pessimistic $38.08, optimistic $131.87).
- **Fill PnL** (marked to mid): $-38.44 on 190 fills, $3,667 traded.
- **Net:** $52.38, pessimistic $-0.36. That is about $60 per day (pessimistic $-0).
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.41 | -14.14 | -9.73 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.19 | -13.74 | -9.55 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 3.82 | -12.24 | -8.42 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| Liu Guoliang purged by June 30, 2027? | 0.92 | -5.00 | -4.08 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 6.60 | -10.57 | -3.96 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.47 | -3.60 | -3.13 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 4.96 | -8.07 | -3.12 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.31 | 0.00 | 3.31 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.93 | 2.33 | 4.26 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.89 | 0.80 | 4.69 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 15.81 | -4.18 | 11.63 |
| Will 4 Jensen Huang affairs be reported by December 31? | 2.20 | 12.06 | 14.26 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 12.29 | 10.00 | 22.29 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.66 | 24.28 | 38.94 |
| Will Spider-Man die in Avengers: Doomsday? | 12.53 | 54.63 | 67.16 |