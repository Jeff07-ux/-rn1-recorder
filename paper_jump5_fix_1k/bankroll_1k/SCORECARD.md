# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $15.78 (pessimistic $7.49, optimistic $20.52).
- **Fill PnL** (marked to mid): $-13.79 on 29 fills, $477 traded.
- **Net:** $1.98, pessimistic $-6.30. That is about $15 per day (pessimistic $-49).
- **Hours with a positive net:** 3 of 4.

- **Open inventory now:** $152.27 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-2.38, pessimistic $-10.66. Inventory at liquidation $147.91 against $152.27 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.20% (pessimistic -0.63%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $15.78 (pessimistic $7.49, optimistic $20.52).
- **Fill PnL** (marked to mid): $-13.79 on 29 fills, $477 traded.
- **Net:** $1.98, pessimistic $-6.30. That is about $15 per day (pessimistic $-49).
- **Hours with a positive net:** 3 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 10 | 9 | 6.80 | -3.69 | 3.11 | -0.94 | -2.40 | 158 |
| 20261220/13 | 9 | 12 | 3.03 | 3.08 | 6.11 | 4.52 | +0.60 | 217 |
| 20261220/17 | 7 | 0 | 0.36 | 1.00 | 1.36 | 1.16 | +nan | 218 |
| 20261220/18 | 7 | 8 | 5.59 | -14.19 | -8.60 | -11.04 | -4.46 | 152 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.07 | -8.07 | -7.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.02 | 0.00 | 0.02 |
| Will JOLTS Job Openings be below 7.4M in November? | 0.02 | 0.00 | 0.02 |
| Will JOLTS Job Openings be at least 8.0M in November? | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.21 | 0.00 | 0.21 |
| Will Canada’s December 2026 unemployment rate be 6.4%? | 0.28 | 0.00 | 0.28 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.29 | 0.00 | 0.29 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.55 | 0.00 | 0.55 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.67 | 0.00 | 0.67 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.92 | 0.00 | 0.92 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 1.30 | 0.00 | 1.30 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 0.64 | 0.76 | 1.40 |
| Will Mexico GDP growth in Q4 2026 be between 2.0% and 2.5%? | 1.25 | 0.64 | 1.88 |
| Will Spider-Man die in Avengers: Doomsday? | 5.00 | 2.11 | 7.11 |