# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $4.71 (pessimistic $1.86, optimistic $5.45).
- **Fill PnL** (marked to mid): $0.00 on 0 fills, $0 traded.
- **Net:** $4.71, pessimistic $1.86. That is about $56 per day (pessimistic $22).
- **Hours with a positive net:** 2 of 2.

- **Open inventory now:** $0.00 across 0 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $4.71, pessimistic $1.86. Inventory at liquidation $0.00 against $0.00 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.94% (pessimistic +0.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $4.71 (pessimistic $1.86, optimistic $5.45).
- **Fill PnL** (marked to mid): $0.00 on 0 fills, $0 traded.
- **Net:** $4.71, pessimistic $1.86. That is about $56 per day (pessimistic $22).
- **Hours with a positive net:** 2 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 0 | 3.61 | 0.00 | 3.61 | 1.38 | +nan | 0 |
| 20261220/22 | 5 | 0 | 1.10 | 0.00 | 1.10 | 0.48 | +nan | 0 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.19 | 0.00 | 0.19 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.27 | 0.00 | 0.27 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.30 | 0.00 | 0.30 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.43 | 0.00 | 0.43 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.19 | 0.00 | 0.19 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.27 | 0.00 | 0.27 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.30 | 0.00 | 0.30 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.43 | 0.00 | 0.43 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.48 | 0.00 | 1.48 |