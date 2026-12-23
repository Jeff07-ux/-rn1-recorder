# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $3.60 (pessimistic $1.60, optimistic $5.65).
- **Fill PnL** (marked to mid): $0.04 on 1 fills, $2 traded.
- **Net:** $3.63, pessimistic $1.63. That is about $44 per day (pessimistic $20).
- **Hours with a positive net:** 2 of 2.

- **Open inventory now:** $2.04 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $3.59, pessimistic $1.59. Inventory at liquidation $2.00 against $2.04 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.73% (pessimistic +0.33%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $3.60 (pessimistic $1.60, optimistic $5.65).
- **Fill PnL** (marked to mid): $0.04 on 1 fills, $2 traded.
- **Net:** $3.63, pessimistic $1.63. That is about $44 per day (pessimistic $20).
- **Hours with a positive net:** 2 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 0 | 1.63 | 0.00 | 1.63 | 0.74 | +nan | 0 |
| 20261223/17 | 5 | 1 | 1.96 | 0.04 | 2.00 | 0.89 | +0.50 | 2 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.29 | 0.00 | 0.29 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.83 | 0.04 | 0.87 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.90 | 0.00 | 0.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.20 | 0.00 | 1.20 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.29 | 0.00 | 0.29 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.83 | 0.04 | 0.87 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.90 | 0.00 | 0.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.20 | 0.00 | 1.20 |