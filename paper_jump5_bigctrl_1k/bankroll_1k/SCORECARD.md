# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $39.26 (pessimistic $17.45, optimistic $54.56).
- **Fill PnL** (marked to mid): $-18.28 on 112 fills, $2,108 traded.
- **Net:** $20.98, pessimistic $-0.83. That is about $62 per day (pessimistic $-2).
- **Hours with a positive net:** 6 of 9.

- **Open inventory now:** $477.31 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $3.73, pessimistic $-18.08. Inventory at liquidation $460.06 against $477.31 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.10% (pessimistic -0.08%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (8.1 h of data).
- **Reward:** $39.26 (pessimistic $17.45, optimistic $54.56).
- **Fill PnL** (marked to mid): $-18.28 on 112 fills, $2,108 traded.
- **Net:** $20.98, pessimistic $-0.83. That is about $62 per day (pessimistic $-2).
- **Hours with a positive net:** 6 of 9.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 10 | 28 | 7.60 | 7.25 | 14.86 | 10.30 | +0.30 | 79 |
| 20261221/02 | 10 | 11 | 3.65 | 0.83 | 4.48 | 2.28 | -0.73 | 132 |
| 20261221/03 | 11 | 7 | 3.84 | 5.02 | 8.86 | 6.70 | -5.79 | 183 |
| 20261221/04 | 10 | 6 | 3.51 | -2.02 | 1.49 | -0.35 | -4.67 | 101 |
| 20261221/04 | 11 | 3 | 1.95 | 0.39 | 2.34 | 1.25 | -0.49 | 158 |
| 20261221/05 | 10 | 17 | 6.13 | -17.34 | -11.21 | -14.57 | -1.91 | 182 |
| 20261221/06 | 9 | 18 | 4.55 | -11.43 | -6.89 | -9.33 | -5.64 | 379 |
| 20261221/07 | 10 | 8 | 3.14 | -4.13 | -0.99 | -2.73 | -3.41 | 345 |
| 20261221/08 | 9 | 14 | 4.88 | 3.16 | 8.04 | 5.62 | -3.21 | 477 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.95 | -18.31 | -16.36 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 2.50 | -4.47 | -1.97 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will India’s Unemployment Rate increase in December? | 1.87 | -3.35 | -1.48 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 3.68 | -4.73 | -1.05 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.04 | 0.00 | 0.04 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 0.05 | 0.00 | 0.05 |
| Will JOLTS Job Openings be at least 8.0M in November? | 1.40 | 0.00 | 1.40 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 2.87 | -1.33 | 1.54 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.56 | 0.00 | 1.56 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.60 | 0.00 | 1.60 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.04 | 0.69 | 1.73 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 4.11 | 7.93 | 12.04 |
| Will Spider-Man die in Avengers: Doomsday? | 2.93 | 12.08 | 15.01 |