# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $35.50 (pessimistic $15.46, optimistic $48.24).
- **Fill PnL** (marked to mid): $-79.64 on 104 fills, $1,881 traded.
- **Net:** $-44.14, pessimistic $-64.18. That is about $-131 per day (pessimistic $-191).
- **Hours with a positive net:** 5 of 9.

- **Open inventory now:** $361.03 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-61.18, pessimistic $-81.22. Inventory at liquidation $343.99 against $361.03 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -4.41% (pessimistic -6.42%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $35.50 (pessimistic $15.46, optimistic $48.24).
- **Fill PnL** (marked to mid): $-79.64 on 104 fills, $1,881 traded.
- **Net:** $-44.14, pessimistic $-64.18. That is about $-131 per day (pessimistic $-191).
- **Hours with a positive net:** 5 of 9.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.94 | -19.42 | -18.48 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.50 | -7.50 | -6.00 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 1.70 | -7.10 | -5.40 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.73 | -6.09 | -3.36 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.23 | -1.50 | -1.27 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.80 | 0.00 | 0.80 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will India’s Unemployment Rate increase in December? | 1.02 | 0.00 | 1.02 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 2.60 | -1.33 | 1.27 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 5.08 | 5.69 | 10.77 |