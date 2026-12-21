# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $37.73 (pessimistic $16.50, optimistic $50.06).
- **Fill PnL** (marked to mid): $-76.68 on 100 fills, $1,741 traded.
- **Net:** $-38.95, pessimistic $-60.18. That is about $-132 per day (pessimistic $-204).
- **Hours with a positive net:** 4 of 8.

- **Open inventory now:** $357.05 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-56.80, pessimistic $-78.03. Inventory at liquidation $339.20 against $357.05 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -3.89% (pessimistic -6.02%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $37.73 (pessimistic $16.50, optimistic $50.06).
- **Fill PnL** (marked to mid): $-76.68 on 100 fills, $1,741 traded.
- **Net:** $-38.95, pessimistic $-60.18. That is about $-132 per day (pessimistic $-204).
- **Hours with a positive net:** 4 of 8.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.71 | -23.92 | -23.22 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.17 | -6.96 | -4.79 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 2.50 | -4.47 | -1.97 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.46 | -1.50 | -1.04 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.05 | 0.00 | 0.05 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 2.48 | -1.45 | 1.02 |
| Will India’s Unemployment Rate increase in December? | 1.02 | 0.00 | 1.02 |
| Will JOLTS Job Openings be at least 8.0M in November? | 1.38 | 0.00 | 1.38 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.05 | 0.65 | 2.70 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 4.51 | 5.69 | 10.20 |