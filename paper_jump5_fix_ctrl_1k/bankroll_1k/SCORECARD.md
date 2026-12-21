# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 9 (7.2 h of data).
- **Reward:** $42.56 (pessimistic $20.45, optimistic $56.58).
- **Fill PnL** (marked to mid): $38.30 on 101 fills, $1,921 traded.
- **Net:** $80.87, pessimistic $58.76. That is about $271 per day (pessimistic $197).
- **Hours with a positive net:** 7 of 9.

- **Open inventory now:** $300.37 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $69.80, pessimistic $47.69. Inventory at liquidation $289.30 against $300.37 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +8.09% (pessimistic +5.88%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (7.2 h of data).
- **Reward:** $42.56 (pessimistic $20.45, optimistic $56.58).
- **Fill PnL** (marked to mid): $38.30 on 101 fills, $1,921 traded.
- **Net:** $80.87, pessimistic $58.76. That is about $271 per day (pessimistic $197).
- **Hours with a positive net:** 7 of 9.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.37 | -4.55 | -4.18 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.88 | -4.00 | -3.12 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.63 | -5.04 | -0.41 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.04 | 0.00 | 0.04 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 0.12 | 0.00 | 0.12 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | 0.00 | 0.14 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.36 | 0.00 | 1.36 |
| Will JOLTS Job Openings be at least 8.0M in November? | 1.38 | 0.00 | 1.38 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 0.43 | 0.97 | 1.40 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 4.04 | 1.61 | 5.65 |
| Will Spider-Man die in Avengers: Doomsday? | 9.47 | 55.64 | 65.11 |