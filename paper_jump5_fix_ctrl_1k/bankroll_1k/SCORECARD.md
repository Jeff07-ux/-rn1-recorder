# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 25 (21.3 h of data).
- **Reward:** $102.01 (pessimistic $46.49, optimistic $142.11).
- **Fill PnL** (marked to mid): $-30.68 on 222 fills, $4,240 traded.
- **Net:** $71.33, pessimistic $15.82. That is about $80 per day (pessimistic $18).
- **Hours with a positive net:** 15 of 25.

- **Open inventory now:** $280.23 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $57.49, pessimistic $1.98. Inventory at liquidation $266.39 against $280.23 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.13% (pessimistic +1.58%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $95.52 (pessimistic $43.14, optimistic $132.92).
- **Fill PnL** (marked to mid): $-26.81 on 213 fills, $4,057 traded.
- **Net:** $68.71, pessimistic $16.34. That is about $81 per day (pessimistic $19).
- **Hours with a positive net:** 14 of 24.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 6.32 | -18.67 | -12.35 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.39 | -14.74 | -10.36 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 4.35 | -13.00 | -8.65 |
| Will Annalisa represent Italy at Eurovision 2027? | 1.22 | -6.50 | -5.28 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 3.60 | -8.07 | -4.47 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.37 | -4.55 | -4.18 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 5.30 | -8.45 | -3.15 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 1.80 | 0.00 | 1.80 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.63 | 2.31 | 3.95 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.30 | 0.80 | 4.10 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.67 | 4.07 | 10.74 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 11.10 | 11.95 | 23.06 |
| Will Spider-Man die in Avengers: Doomsday? | 13.32 | 63.10 | 76.41 |