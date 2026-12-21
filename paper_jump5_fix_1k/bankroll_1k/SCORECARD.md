# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 10 (8.2 h of data).
- **Reward:** $45.09 (pessimistic $21.03, optimistic $58.95).
- **Fill PnL** (marked to mid): $-97.20 on 51 fills, $952 traded.
- **Net:** $-52.11, pessimistic $-76.17. That is about $-153 per day (pessimistic $-223).
- **Hours with a positive net:** 4 of 10.

- **Open inventory now:** $336.62 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-89.21, pessimistic $-113.27. Inventory at liquidation $299.52 against $336.62 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -5.21% (pessimistic -7.62%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 10 (8.2 h of data).
- **Reward:** $45.09 (pessimistic $21.03, optimistic $58.95).
- **Fill PnL** (marked to mid): $-97.20 on 51 fills, $952 traded.
- **Net:** $-52.11, pessimistic $-76.17. That is about $-153 per day (pessimistic $-223).
- **Hours with a positive net:** 4 of 10.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 10 | 9 | 6.80 | -3.69 | 3.11 | -0.94 | -2.40 | 158 |
| 20261220/13 | 9 | 12 | 3.03 | 3.08 | 6.11 | 4.52 | +0.60 | 217 |
| 20261220/17 | 7 | 0 | 0.36 | 1.00 | 1.36 | 1.16 | +nan | 218 |
| 20261220/18 | 7 | 8 | 5.59 | -14.19 | -8.60 | -11.04 | -4.46 | 152 |
| 20261220/19 | 8 | 3 | 5.89 | 2.32 | 8.21 | 4.56 | -1.73 | 95 |
| 20261220/20 | 9 | 6 | 6.69 | -20.16 | -13.47 | -17.22 | -1.04 | 256 |
| 20261220/21 | 8 | 6 | 5.36 | -6.10 | -0.74 | -3.63 | +0.51 | 318 |
| 20261220/22 | 7 | 3 | 3.82 | -33.95 | -30.13 | -32.12 | -0.56 | 290 |
| 20261220/23 | 8 | 0 | 1.95 | -9.95 | -8.00 | -9.02 | +nan | 280 |
| 20261220/23 | 9 | 4 | 5.59 | -15.56 | -9.97 | -12.44 | -8.88 | 337 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 14.30 | -54.75 | -40.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.35 | -12.57 | -10.21 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.78 | -10.60 | -7.82 |
| Anthropic announces its own chip before 2028? | 2.68 | -7.00 | -4.32 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.00 | -3.56 | -2.56 |
| Will the Ornn H200 Index be between $5.50 and $6.00 on December 31, 2026? | 0.01 | 0.00 | 0.01 |
| Will JOLTS Job Openings be below 7.4M in November? | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.18 | 0.00 | 0.18 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.22 | 0.00 | 1.22 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 1.30 | 0.00 | 1.30 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 0.64 | 0.76 | 1.40 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 0.79 | 0.78 | 1.56 |
| Will Mexico GDP growth in Q4 2026 be between 2.0% and 2.5%? | 1.25 | 0.64 | 1.88 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 2.08 | 0.00 | 2.08 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 3.28 | 0.00 | 3.28 |