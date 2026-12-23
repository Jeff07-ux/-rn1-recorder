# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 6 (5.0 h of data).
- **Reward:** $10.09 (pessimistic $4.28, optimistic $13.44).
- **Fill PnL** (marked to mid): $-0.07 on 1 fills, $2 traded.
- **Net:** $10.02, pessimistic $4.20. That is about $48 per day (pessimistic $20).
- **Hours with a positive net:** 6 of 6.

- **Open inventory now:** $1.93 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $9.94, pessimistic $4.12. Inventory at liquidation $1.85 against $1.93 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.00% (pessimistic +0.84%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.0 h of data).
- **Reward:** $10.09 (pessimistic $4.28, optimistic $13.44).
- **Fill PnL** (marked to mid): $-0.07 on 1 fills, $2 traded.
- **Net:** $10.02, pessimistic $4.20. That is about $48 per day (pessimistic $20).
- **Hours with a positive net:** 6 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 0 | 1.63 | 0.00 | 1.63 | 0.74 | +nan | 0 |
| 20261223/17 | 5 | 1 | 1.96 | 0.04 | 2.00 | 0.89 | +0.50 | 2 |
| 20261223/18 | 5 | 0 | 2.56 | 0.00 | 2.56 | 0.74 | +nan | 2 |
| 20261223/19 | 5 | 0 | 2.31 | -0.11 | 2.20 | 1.08 | +nan | 2 |
| 20261223/19 | 4 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 2 |
| 20261223/20 | 4 | 0 | 1.56 | 0.00 | 1.56 | 0.72 | +nan | 2 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.01 | 0.00 | 0.01 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.29 | 0.00 | 0.29 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.38 | 0.00 | 0.38 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.41 | 0.00 | 0.41 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.44 | 0.00 | 0.44 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.52 | 0.00 | 0.52 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.54 | 0.00 | 0.54 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.58 | 0.00 | 0.58 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.58 | 0.00 | 0.58 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.74 | 0.00 | 0.74 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.90 | 0.00 | 0.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.52 | -0.07 | 2.45 |