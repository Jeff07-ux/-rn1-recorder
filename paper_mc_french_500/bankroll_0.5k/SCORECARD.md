# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 5 (4.0 h of data).
- **Reward:** $8.52 (pessimistic $3.55, optimistic $10.88).
- **Fill PnL** (marked to mid): $-0.07 on 1 fills, $2 traded.
- **Net:** $8.45, pessimistic $3.48. That is about $50 per day (pessimistic $21).
- **Hours with a positive net:** 5 of 5.

- **Open inventory now:** $1.93 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $8.37, pessimistic $3.40. Inventory at liquidation $1.85 against $1.93 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +1.69% (pessimistic +0.70%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.0 h of data).
- **Reward:** $8.52 (pessimistic $3.55, optimistic $10.88).
- **Fill PnL** (marked to mid): $-0.07 on 1 fills, $2 traded.
- **Net:** $8.45, pessimistic $3.48. That is about $50 per day (pessimistic $21).
- **Hours with a positive net:** 5 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 0 | 1.63 | 0.00 | 1.63 | 0.74 | +nan | 0 |
| 20261223/17 | 5 | 1 | 1.96 | 0.04 | 2.00 | 0.89 | +0.50 | 2 |
| 20261223/18 | 5 | 0 | 2.56 | 0.00 | 2.56 | 0.74 | +nan | 2 |
| 20261223/19 | 5 | 0 | 2.31 | -0.11 | 2.20 | 1.08 | +nan | 2 |
| 20261223/19 | 4 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 2 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.02 | 0.00 | 0.02 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.03 | 0.00 | 0.03 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.29 | 0.00 | 0.29 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.41 | 0.00 | 0.41 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.44 | 0.00 | 0.44 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.58 | 0.00 | 0.58 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.58 | 0.00 | 0.58 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.74 | 0.00 | 0.74 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.90 | 0.00 | 0.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.22 | 0.00 | 1.22 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.52 | -0.07 | 2.45 |