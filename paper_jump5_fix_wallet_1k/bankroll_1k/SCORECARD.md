# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 17 (14.2 h of data).
- **Reward:** $64.58 (pessimistic $30.17, optimistic $88.44).
- **Fill PnL** (marked to mid): $5.62 on 156 fills, $2,866 traded.
- **Net:** $70.20, pessimistic $35.78. That is about $118 per day (pessimistic $60).
- **Hours with a positive net:** 10 of 17.

- **Open inventory now:** $359.55 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $63.47, pessimistic $29.05. Inventory at liquidation $352.82 against $359.55 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.02% (pessimistic +3.58%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 17 (14.2 h of data).
- **Reward:** $64.58 (pessimistic $30.17, optimistic $88.44).
- **Fill PnL** (marked to mid): $5.62 on 156 fills, $2,866 traded.
- **Net:** $70.20, pessimistic $35.78. That is about $118 per day (pessimistic $60).
- **Hours with a positive net:** 10 of 17.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.41 | -14.14 | -9.73 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.19 | -13.74 | -9.55 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 1.91 | -10.89 | -8.98 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 3.14 | -7.08 | -3.94 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 2.00 | -4.60 | -2.60 |
| Will India’s Unemployment Rate increase in December? | 1.36 | -3.21 | -1.85 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.14 | -1.89 | -1.75 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 1.80 | 0.00 | 1.80 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.33 | 0.80 | 3.13 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.48 | 2.33 | 3.81 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 7.55 | 9.92 | 17.48 |
| Will Spider-Man die in Avengers: Doomsday? | 10.83 | 63.66 | 74.49 |