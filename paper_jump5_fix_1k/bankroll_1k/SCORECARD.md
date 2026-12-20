# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 2 (1.9 h of data).
- **Reward:** $9.83 (pessimistic $4.18, optimistic $12.24).
- **Fill PnL** (marked to mid): $-0.61 on 21 fills, $345 traded.
- **Net:** $9.22, pessimistic $3.58. That is about $116 per day (pessimistic $45).
- **Hours with a positive net:** 2 of 2.

- **Open inventory now:** $217.37 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-3.91, pessimistic $-9.55. Inventory at liquidation $204.24 against $217.37 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.92% (pessimistic +0.36%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (1.9 h of data).
- **Reward:** $9.83 (pessimistic $4.18, optimistic $12.24).
- **Fill PnL** (marked to mid): $-0.61 on 21 fills, $345 traded.
- **Net:** $9.22, pessimistic $3.58. That is about $116 per day (pessimistic $45).
- **Hours with a positive net:** 2 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 10 | 9 | 6.80 | -3.69 | 3.11 | -0.94 | -2.40 | 158 |
| 20261220/13 | 9 | 12 | 3.03 | 3.08 | 6.11 | 4.52 | +0.60 | 217 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 1.99 | -2.00 | -0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.21 | 0.00 | 0.21 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.37 | 0.00 | 0.37 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.44 | 0.00 | 0.44 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.46 | 0.00 | 0.46 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.55 | 0.00 | 0.55 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.44 | 0.00 | 0.44 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.46 | 0.00 | 0.46 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.55 | 0.00 | 0.55 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.92 | 0.00 | 0.92 |
| Will India’s Unemployment Rate increase in December? | 1.19 | 0.00 | 1.19 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 1.30 | 0.00 | 1.30 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 0.64 | 0.76 | 1.40 |
| Will Mexico GDP growth in Q4 2026 be between 2.0% and 2.5%? | 1.25 | 0.64 | 1.88 |