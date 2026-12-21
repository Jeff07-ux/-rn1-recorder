# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $54.21 (pessimistic $24.45, optimistic $73.69).
- **Fill PnL** (marked to mid): $-76.71 on 141 fills, $2,377 traded.
- **Net:** $-22.50, pessimistic $-52.26. That is about $-48 per day (pessimistic $-112).
- **Hours with a positive net:** 8 of 13.

- **Open inventory now:** $491.38 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-45.44, pessimistic $-75.20. Inventory at liquidation $468.44 against $491.38 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.25% (pessimistic -5.23%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $54.21 (pessimistic $24.45, optimistic $73.69).
- **Fill PnL** (marked to mid): $-76.71 on 141 fills, $2,377 traded.
- **Net:** $-22.50, pessimistic $-52.26. That is about $-48 per day (pessimistic $-112).
- **Hours with a positive net:** 8 of 13.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.96 | -17.15 | -13.19 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.68 | -8.84 | -6.16 |
| Will Microsoft acquire or acquihire an AI lab before 2028? | 0.28 | -2.70 | -2.42 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.78 | -2.90 | -2.12 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will India’s Unemployment Rate increase in December? | 1.87 | -3.35 | -1.48 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 1.54 | 0.00 | 1.54 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will JOLTS Job Openings be at least 8.0M in November? | 2.13 | 0.00 | 2.13 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 3.36 | -1.05 | 2.30 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.63 | 2.31 | 3.95 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 7.34 | 7.87 | 15.21 |