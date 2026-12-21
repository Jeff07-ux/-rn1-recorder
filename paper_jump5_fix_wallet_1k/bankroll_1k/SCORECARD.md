# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 22 (18.3 h of data).
- **Reward:** $81.15 (pessimistic $37.00, optimistic $113.08).
- **Fill PnL** (marked to mid): $-10.90 on 184 fills, $3,567 traded.
- **Net:** $70.25, pessimistic $26.10. That is about $92 per day (pessimistic $34).
- **Hours with a positive net:** 13 of 22.

- **Open inventory now:** $409.87 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $58.13, pessimistic $13.98. Inventory at liquidation $397.75 against $409.87 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.03% (pessimistic +2.61%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 22 (18.3 h of data).
- **Reward:** $81.15 (pessimistic $37.00, optimistic $113.08).
- **Fill PnL** (marked to mid): $-10.90 on 184 fills, $3,567 traded.
- **Net:** $70.25, pessimistic $26.10. That is about $92 per day (pessimistic $34).
- **Hours with a positive net:** 13 of 22.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 3.06 | -18.06 | -15.00 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.41 | -14.14 | -9.73 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.19 | -13.74 | -9.55 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 3.14 | -12.24 | -9.09 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 3.14 | -7.08 | -3.94 |
| Will India’s Unemployment Rate increase in December? | 1.36 | -3.21 | -1.85 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.14 | -1.89 | -1.75 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.48 | 2.33 | 3.81 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.21 | 0.80 | 4.01 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.49 | 4.02 | 9.51 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 9.24 | 7.10 | 16.33 |
| Will Spider-Man die in Avengers: Doomsday? | 11.89 | 62.01 | 73.90 |