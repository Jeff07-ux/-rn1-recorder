# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 32 (28.0 h of data).
- **Reward:** $133.87 (pessimistic $56.96, optimistic $189.12).
- **Fill PnL** (marked to mid): $-140.48 on 255 fills, $4,947 traded.
- **Net:** $-6.61, pessimistic $-83.51. That is about $-6 per day (pessimistic $-72).
- **Hours with a positive net:** 19 of 32.

- **Open inventory now:** $322.62 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-21.20, pessimistic $-98.10. Inventory at liquidation $308.03 against $322.62 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.66% (pessimistic -8.35%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $96.14 (pessimistic $40.47, optimistic $139.06).
- **Fill PnL** (marked to mid): $-63.80 on 155 fills, $3,206 traded.
- **Net:** $32.34, pessimistic $-23.33. That is about $37 per day (pessimistic $-27).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 17 | 8.69 | -16.75 | -8.05 | -13.06 | -1.10 | 160 |
| 20261221/01 | 9 | 29 | 6.85 | -27.88 | -21.03 | -25.11 | +0.35 | 139 |
| 20261221/02 | 10 | 9 | 3.38 | -1.68 | 1.70 | -0.34 | -0.84 | 176 |
| 20261221/03 | 11 | 6 | 3.55 | 4.31 | 7.86 | 5.88 | -10.43 | 157 |
| 20261221/04 | 10 | 5 | 3.39 | -4.46 | -1.07 | -2.83 | -5.81 | 146 |
| 20261221/04 | 10 | 3 | 1.85 | -0.40 | 1.45 | 0.42 | -0.49 | 201 |
| 20261221/05 | 8 | 8 | 5.40 | 12.24 | 17.64 | 14.74 | -3.13 | 119 |
| 20261221/06 | 9 | 23 | 4.62 | -42.06 | -37.44 | -39.89 | -4.93 | 357 |
| 20261221/07 | 9 | 8 | 2.71 | -1.37 | 1.34 | -0.10 | -3.41 | 326 |
| 20261221/08 | 8 | 14 | 4.68 | 2.28 | 6.96 | 4.68 | -3.21 | 447 |
| 20261221/09 | 8 | 4 | 5.25 | 2.56 | 7.81 | 5.12 | +0.66 | 424 |
| 20261221/10 | 5 | 0 | 0.39 | 1.32 | 1.71 | 1.49 | +nan | 426 |
| 20261221/10 | 9 | 15 | 3.46 | -4.83 | -1.37 | -3.28 | -1.75 | 491 |
| 20261221/11 | 7 | 0 | 2.32 | 1.31 | 3.62 | 2.35 | +nan | 370 |
| 20261221/12 | 10 | 2 | 3.00 | 2.70 | 5.70 | 3.98 | -1.25 | 229 |
| 20261221/13 | 9 | 3 | 3.59 | -4.73 | -1.15 | -3.19 | -3.00 | 353 |
| 20261221/14 | 10 | 6 | 3.87 | -4.19 | -0.33 | -2.68 | -3.50 | 372 |
| 20261221/15 | 10 | 1 | 3.38 | -2.22 | 1.16 | -0.87 | -12.00 | 329 |
| 20261221/15 | 9 | 0 | 2.01 | 0.60 | 2.61 | 1.38 | +nan | 330 |
| 20261221/16 | 11 | 10 | 5.32 | -19.76 | -14.44 | -17.46 | -2.71 | 314 |
| 20261221/17 | 11 | 2 | 5.38 | -15.65 | -10.26 | -13.41 | -20.83 | 343 |
| 20261221/18 | 9 | 2 | 4.16 | 0.61 | 4.76 | 2.19 | +1.48 | 253 |
| 20261221/19 | 12 | 5 | 3.33 | -1.82 | 1.51 | -0.35 | -1.73 | 372 |
| 20261221/20 | 11 | 15 | 5.33 | 4.93 | 10.26 | 7.05 | -0.91 | 259 |
| 20261221/23 | 12 | 3 | 5.83 | -0.40 | 5.43 | 1.73 | +0.12 | 201 |
| 20261222/00 | 10 | 7 | 4.97 | -8.53 | -3.56 | -6.56 | -0.02 | 245 |
| 20261222/01 | 12 | 11 | 5.58 | -10.33 | -4.75 | -8.12 | -1.61 | 334 |
| 20261222/02 | 12 | 7 | 4.32 | -5.06 | -0.74 | -3.27 | +0.05 | 415 |
| 20261222/03 | 11 | 6 | 6.04 | -1.29 | 4.75 | 1.55 | +0.93 | 418 |
| 20261222/04 | 10 | 7 | 3.89 | 5.22 | 9.10 | 6.53 | -1.21 | 495 |
| 20261222/04 | 9 | 4 | 1.81 | 24.12 | 25.93 | 24.88 | +0.29 | 496 |
| 20261222/05 | 11 | 23 | 5.53 | -29.25 | -23.72 | -26.99 | -2.70 | 323 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.96 | -17.15 | -13.19 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.68 | -13.00 | -9.32 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 16.37 | -24.19 | -7.82 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.64 | -9.59 | -4.95 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.96 | -5.00 | -4.04 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 0.45 | -3.60 | -3.15 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Liu Guoliang purged by March 31, 2027? | 1.33 | 1.70 | 3.03 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.88 | 2.31 | 4.19 |
| Daniel Ortega out as leader of Nicaragua by December 31, 2027? | 1.05 | 3.65 | 4.70 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.96 | -0.01 | 4.95 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 12.75 | -3.75 | 9.01 |
| Will 4 Jensen Huang affairs be reported by December 31? | 2.28 | 7.64 | 9.91 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 13.25 | 15.96 | 29.21 |