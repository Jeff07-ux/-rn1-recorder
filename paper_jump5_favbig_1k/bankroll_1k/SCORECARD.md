# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $42.06 (pessimistic $18.67, optimistic $58.42).
- **Fill PnL** (marked to mid): $-13.44 on 123 fills, $2,253 traded.
- **Net:** $28.62, pessimistic $5.24. That is about $68 per day (pessimistic $12).
- **Hours with a positive net:** 9 of 12.

- **Open inventory now:** $532.01 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $7.13, pessimistic $-16.25. Inventory at liquidation $510.52 against $532.01 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.86% (pessimistic +0.52%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $42.06 (pessimistic $18.67, optimistic $58.42).
- **Fill PnL** (marked to mid): $-13.44 on 123 fills, $2,253 traded.
- **Net:** $28.62, pessimistic $5.24. That is about $68 per day (pessimistic $12).
- **Hours with a positive net:** 9 of 12.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 10 | 27 | 6.75 | 11.58 | 18.33 | 14.30 | +0.65 | 75 |
| 20261221/02 | 10 | 11 | 2.89 | 2.47 | 5.36 | 3.62 | -0.47 | 138 |
| 20261221/03 | 11 | 7 | 2.98 | 4.52 | 7.49 | 5.78 | -5.79 | 193 |
| 20261221/04 | 10 | 6 | 2.96 | -1.73 | 1.23 | -0.36 | -4.67 | 107 |
| 20261221/04 | 11 | 3 | 1.56 | 0.32 | 1.88 | 0.98 | -0.49 | 163 |
| 20261221/05 | 10 | 15 | 5.54 | -15.38 | -9.84 | -12.89 | -1.83 | 179 |
| 20261221/06 | 9 | 18 | 4.26 | -15.24 | -10.97 | -13.29 | -5.64 | 431 |
| 20261221/07 | 9 | 8 | 3.09 | -4.34 | -1.25 | -2.97 | -3.41 | 396 |
| 20261221/08 | 9 | 14 | 4.42 | 3.30 | 7.72 | 5.52 | -3.21 | 529 |
| 20261221/09 | 8 | 4 | 4.26 | 2.34 | 6.60 | 4.32 | +0.66 | 506 |
| 20261221/10 | 4 | 0 | 0.29 | 1.71 | 2.00 | 1.85 | +nan | 508 |
| 20261221/10 | 8 | 10 | 3.06 | -2.98 | 0.08 | -1.63 | -1.54 | 532 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.93 | -17.15 | -13.22 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will India’s Unemployment Rate increase in December? | 1.87 | -3.35 | -1.48 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 3.68 | -4.73 | -1.05 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 1.17 | 0.00 | 1.17 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 2.65 | -1.45 | 1.20 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.56 | 0.00 | 1.56 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.56 | 0.00 | 1.56 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.04 | 0.40 | 2.44 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.64 | 2.31 | 3.95 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 5.81 | 7.55 | 13.36 |
| Will Spider-Man die in Avengers: Doomsday? | 3.18 | 11.00 | 14.18 |