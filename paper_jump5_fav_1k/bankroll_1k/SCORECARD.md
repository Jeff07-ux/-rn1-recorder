# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 10 (9.1 h of data).
- **Reward:** $39.65 (pessimistic $17.58, optimistic $53.99).
- **Fill PnL** (marked to mid): $-77.36 on 118 fills, $2,129 traded.
- **Net:** $-37.71, pessimistic $-59.78. That is about $-100 per day (pessimistic $-158).
- **Hours with a positive net:** 6 of 10.

- **Open inventory now:** $482.33 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-58.99, pessimistic $-81.06. Inventory at liquidation $461.05 against $482.33 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -3.77% (pessimistic -5.98%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 10 (9.1 h of data).
- **Reward:** $39.65 (pessimistic $17.58, optimistic $53.99).
- **Fill PnL** (marked to mid): $-77.36 on 118 fills, $2,129 traded.
- **Net:** $-37.71, pessimistic $-59.78. That is about $-100 per day (pessimistic $-158).
- **Hours with a positive net:** 6 of 10.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.92 | -18.31 | -16.39 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.59 | -7.50 | -5.91 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 1.70 | -7.10 | -5.40 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will India’s Unemployment Rate increase in December? | 1.87 | -3.35 | -1.48 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.23 | -1.50 | -1.27 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.80 | 0.00 | 0.80 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 2.60 | -1.33 | 1.27 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.04 | 0.69 | 1.74 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 5.64 | 8.15 | 13.79 |