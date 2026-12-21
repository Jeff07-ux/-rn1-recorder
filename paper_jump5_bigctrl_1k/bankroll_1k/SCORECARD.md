# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 14 (12.2 h of data).
- **Reward:** $53.81 (pessimistic $24.03, optimistic $75.20).
- **Fill PnL** (marked to mid): $-9.82 on 133 fills, $2,420 traded.
- **Net:** $44.00, pessimistic $14.22. That is about $87 per day (pessimistic $28).
- **Hours with a positive net:** 10 of 14.

- **Open inventory now:** $216.87 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $34.27, pessimistic $4.49. Inventory at liquidation $207.14 against $216.87 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +4.40% (pessimistic +1.42%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 14 (12.2 h of data).
- **Reward:** $53.81 (pessimistic $24.03, optimistic $75.20).
- **Fill PnL** (marked to mid): $-9.82 on 133 fills, $2,420 traded.
- **Net:** $44.00, pessimistic $14.22. That is about $87 per day (pessimistic $28).
- **Hours with a positive net:** 10 of 14.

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
| 20261221/09 | 9 | 4 | 5.54 | 2.12 | 7.66 | 4.79 | +0.66 | 454 |
| 20261221/10 | 5 | 0 | 0.39 | 1.42 | 1.81 | 1.59 | +nan | 456 |
| 20261221/10 | 9 | 11 | 3.38 | -5.98 | -2.60 | -4.49 | -1.27 | 498 |
| 20261221/11 | 8 | 2 | 2.49 | 8.64 | 11.13 | 9.74 | -0.00 | 306 |
| 20261221/12 | 10 | 4 | 2.75 | 2.27 | 5.02 | 3.42 | -0.12 | 217 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.96 | -17.15 | -13.19 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will India’s Unemployment Rate increase in December? | 1.87 | -3.35 | -1.48 |
| Will Microsoft acquire or acquihire an AI lab before 2028? | 0.63 | -2.10 | -1.47 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 3.68 | -4.73 | -1.05 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.04 | 0.00 | 0.04 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.04 | 0.00 | 0.04 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 3.36 | -1.45 | 1.91 |
| Will JOLTS Job Openings be at least 8.0M in November? | 2.13 | 0.00 | 2.13 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.71 | 0.80 | 3.51 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 3.89 | -0.01 | 3.88 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.63 | 2.31 | 3.95 |
| Will Spider-Man die in Avengers: Doomsday? | 3.94 | 11.84 | 15.78 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 6.87 | 15.04 | 21.91 |