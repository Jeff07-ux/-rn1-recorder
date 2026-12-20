# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $6.80 (pessimistic $2.75, optimistic $8.42).
- **Fill PnL** (marked to mid): $-3.69 on 9 fills, $161 traded.
- **Net:** $3.11, pessimistic $-0.94. That is about $75 per day (pessimistic $-23).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $157.63 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-3.01, pessimistic $-7.06. Inventory at liquidation $151.51 against $157.63 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.31% (pessimistic -0.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $6.80 (pessimistic $2.75, optimistic $8.42).
- **Fill PnL** (marked to mid): $-3.69 on 9 fills, $161 traded.
- **Net:** $3.11, pessimistic $-0.94. That is about $75 per day (pessimistic $-23).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 10 | 9 | 6.80 | -3.69 | 3.11 | -0.94 | -2.40 | 158 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 1.07 | -4.00 | -2.93 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.21 | 0.00 | 0.21 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.46 | 0.00 | 0.46 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.55 | 0.00 | 0.55 |
| Will India’s Unemployment Rate increase in December? | 1.08 | -0.19 | 0.89 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.92 | 0.00 | 0.92 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.21 | 0.00 | 0.21 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.46 | 0.00 | 0.46 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.55 | 0.00 | 0.55 |
| Will India’s Unemployment Rate increase in December? | 1.08 | -0.19 | 0.89 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.92 | 0.00 | 0.92 |
| Will Mexico GDP growth in Q4 2026 be between 2.0% and 2.5%? | 0.70 | 0.50 | 1.20 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 1.30 | 0.00 | 1.30 |