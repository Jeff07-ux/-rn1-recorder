# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $6.15 (pessimistic $2.34, optimistic $7.97).
- **Fill PnL** (marked to mid): $0.04 on 1 fills, $2 traded.
- **Net:** $6.19, pessimistic $2.37. That is about $50 per day (pessimistic $19).
- **Hours with a positive net:** 3 of 3.

- **Open inventory now:** $2.04 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $6.15, pessimistic $2.33. Inventory at liquidation $2.00 against $2.04 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +1.24% (pessimistic +0.47%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $6.15 (pessimistic $2.34, optimistic $7.97).
- **Fill PnL** (marked to mid): $0.04 on 1 fills, $2 traded.
- **Net:** $6.19, pessimistic $2.37. That is about $50 per day (pessimistic $19).
- **Hours with a positive net:** 3 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 0 | 1.63 | 0.00 | 1.63 | 0.74 | +nan | 0 |
| 20261223/17 | 5 | 1 | 1.96 | 0.04 | 2.00 | 0.89 | +0.50 | 2 |
| 20261223/18 | 5 | 0 | 2.56 | 0.00 | 2.56 | 0.74 | +nan | 2 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.01 | 0.00 | 0.01 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.29 | 0.00 | 0.29 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.58 | 0.00 | 0.58 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.58 | 0.00 | 0.58 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.29 | 0.00 | 0.29 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.58 | 0.00 | 0.58 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.58 | 0.00 | 0.58 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.74 | 0.00 | 0.74 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.90 | 0.00 | 0.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.20 | 0.00 | 1.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.44 | 0.04 | 1.48 |