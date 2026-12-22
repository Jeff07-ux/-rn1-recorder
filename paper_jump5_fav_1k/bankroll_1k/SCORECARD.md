# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 48 (42.2 h of data).
- **Reward:** $187.47 (pessimistic $79.71, optimistic $268.77).
- **Fill PnL** (marked to mid): $-162.69 on 461 fills, $9,162 traded.
- **Net:** $24.78, pessimistic $-82.98. That is about $14 per day (pessimistic $-47).
- **Hours with a positive net:** 24 of 48.

- **Open inventory now:** $215.78 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $3.60, pessimistic $-104.16. Inventory at liquidation $194.60 against $215.78 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.48% (pessimistic -8.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $107.47 (pessimistic $45.18, optimistic $155.86).
- **Fill PnL** (marked to mid): $-64.60 on 273 fills, $5,730 traded.
- **Net:** $42.87, pessimistic $-19.43. That is about $49 per day (pessimistic $-22).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 16 | 8.30 | -17.05 | -8.75 | -13.55 | -1.16 | 157 |
| 20261221/01 | 9 | 28 | 6.14 | -26.39 | -20.25 | -23.89 | +0.56 | 131 |
| 20261221/02 | 10 | 9 | 2.66 | -1.68 | 0.98 | -0.62 | -0.90 | 172 |
| 20261221/03 | 11 | 6 | 2.63 | 4.08 | 6.71 | 5.20 | -10.43 | 153 |
| 20261221/04 | 10 | 5 | 2.66 | -4.46 | -1.80 | -3.21 | -5.81 | 141 |
| 20261221/04 | 10 | 3 | 1.39 | -0.25 | 1.14 | 0.35 | -0.49 | 197 |
| 20261221/05 | 9 | 6 | 5.08 | 10.19 | 15.27 | 12.53 | -3.50 | 96 |
| 20261221/06 | 10 | 23 | 4.12 | -42.57 | -38.45 | -40.66 | -4.93 | 393 |
| 20261221/07 | 9 | 8 | 2.53 | -1.52 | 1.01 | -0.34 | -3.41 | 361 |
| 20261221/08 | 8 | 14 | 4.16 | 2.28 | 6.44 | 4.40 | -3.21 | 482 |
| 20261221/09 | 8 | 4 | 4.35 | 2.85 | 7.20 | 4.93 | +0.66 | 460 |
| 20261221/10 | 5 | 0 | 0.34 | 1.62 | 1.95 | 1.77 | +nan | 462 |
| 20261221/10 | 9 | 14 | 3.04 | -3.90 | -0.85 | -2.52 | -1.79 | 518 |
| 20261221/11 | 7 | 0 | 1.91 | 1.46 | 3.37 | 2.29 | +nan | 396 |
| 20261221/12 | 10 | 2 | 2.34 | 3.34 | 5.68 | 4.30 | -1.25 | 256 |
| 20261221/13 | 9 | 3 | 3.13 | -4.73 | -1.61 | -3.43 | -3.00 | 380 |
| 20261221/14 | 10 | 11 | 3.53 | -14.21 | -10.68 | -12.86 | -1.50 | 571 |
| 20261221/15 | 8 | 1 | 2.96 | -3.08 | -0.11 | -1.87 | -12.00 | 528 |
| 20261221/15 | 7 | 0 | 1.42 | 2.65 | 4.07 | 3.24 | +nan | 530 |
| 20261221/16 | 10 | 10 | 3.41 | -8.40 | -4.99 | -7.00 | -1.08 | 443 |
| 20261221/17 | 11 | 0 | 4.23 | -7.47 | -3.24 | -5.67 | +nan | 436 |
| 20261221/18 | 10 | 2 | 2.66 | 3.50 | 6.16 | 4.53 | +1.48 | 324 |
| 20261221/19 | 10 | 8 | 2.70 | -5.70 | -3.00 | -4.56 | -0.85 | 487 |
| 20261221/20 | 10 | 15 | 4.33 | 11.35 | 15.68 | 13.09 | -0.91 | 351 |
| 20261221/23 | 11 | 3 | 4.60 | 51.71 | 56.32 | 53.33 | +0.12 | 214 |
| 20261222/00 | 10 | 7 | 3.76 | -5.48 | -1.72 | -4.08 | +0.19 | 307 |
| 20261222/01 | 11 | 11 | 4.09 | -9.02 | -4.93 | -7.48 | -1.37 | 348 |
| 20261222/02 | 12 | 6 | 3.65 | 2.54 | 6.19 | 3.97 | -0.56 | 388 |
| 20261222/03 | 12 | 5 | 4.09 | 2.08 | 6.17 | 4.05 | +1.06 | 338 |
| 20261222/04 | 11 | 2 | 3.68 | -9.87 | -6.19 | -8.65 | -2.35 | 467 |
| 20261222/04 | 9 | 4 | 1.57 | 18.40 | 19.97 | 19.06 | +0.29 | 463 |
| 20261222/05 | 11 | 32 | 4.33 | -53.40 | -49.07 | -51.65 | -3.16 | 325 |
| 20261222/06 | 11 | 11 | 6.15 | 0.12 | 6.27 | 3.17 | +0.56 | 382 |
| 20261222/07 | 12 | 7 | 5.10 | 3.42 | 8.52 | 5.32 | -2.90 | 328 |
| 20261222/08 | 13 | 12 | 4.77 | -10.04 | -5.28 | -8.39 | -1.34 | 429 |
| 20261222/09 | 10 | 1 | 3.01 | -1.77 | 1.24 | -0.71 | +0.50 | 461 |
| 20261222/10 | 10 | 2 | 1.00 | -2.17 | -1.17 | -1.72 | -1.00 | 502 |
| 20261222/10 | 10 | 5 | 3.20 | -9.74 | -6.54 | -8.48 | -1.50 | 449 |
| 20261222/11 | 9 | 7 | 3.38 | -3.82 | -0.44 | -2.50 | -0.96 | 450 |
| 20261222/12 | 13 | 18 | 6.00 | -14.02 | -8.02 | -11.25 | -2.25 | 493 |
| 20261222/13 | 11 | 18 | 5.58 | -39.48 | -33.90 | -36.61 | +1.39 | 307 |
| 20261222/14 | 15 | 13 | 6.30 | 2.53 | 8.83 | 5.57 | -1.38 | 417 |
| 20261222/15 | 13 | 5 | 3.48 | -3.03 | 0.46 | -1.58 | -1.00 | 435 |
| 20261222/15 | 12 | 9 | 3.13 | -10.10 | -6.98 | -8.90 | -2.87 | 509 |
| 20261222/16 | 14 | 25 | 5.11 | 19.29 | 24.39 | 21.43 | +0.09 | 445 |
| 20261222/17 | 16 | 23 | 7.79 | 23.80 | 31.59 | 27.58 | -0.10 | 365 |
| 20261222/18 | 18 | 18 | 7.37 | -9.09 | -1.72 | -6.02 | -0.02 | 266 |
| 20261222/19 | 18 | 29 | 6.33 | -7.44 | -1.11 | -4.89 | -2.96 | 216 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.37 | -34.77 | -20.40 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.89 | -32.88 | -14.99 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.04 | -17.15 | -13.11 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 3.16 | -12.54 | -9.38 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.87 | -10.20 | -7.33 |
| Italy Election: PD & M5S Run in Same Coalition? | 1.80 | -6.60 | -4.80 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.94 | 1.71 | 4.65 |
| US x Iran effective ceasefire continues through December 25, 2026? | 3.09 | 4.29 | 7.38 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.31 | 3.11 | 7.42 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.97 | 5.62 | 10.59 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 3.14 | 7.61 | 10.75 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 7.87 | 5.47 | 13.34 |
| Will 4 Jensen Huang affairs be reported by December 31? | 7.48 | 8.71 | 16.18 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 17.12 | 20.99 | 38.11 |