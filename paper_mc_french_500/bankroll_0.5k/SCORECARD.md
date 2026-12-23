# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 7 (6.0 h of data).
- **Reward:** $11.89 (pessimistic $5.19, optimistic $15.80).
- **Fill PnL** (marked to mid): $-2.29 on 6 fills, $37 traded.
- **Net:** $9.60, pessimistic $2.90. That is about $38 per day (pessimistic $12).
- **Hours with a positive net:** 6 of 7.

- **Open inventory now:** $32.64 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $8.88, pessimistic $2.18. Inventory at liquidation $31.92 against $32.64 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +1.92% (pessimistic +0.58%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.0 h of data).
- **Reward:** $11.89 (pessimistic $5.19, optimistic $15.80).
- **Fill PnL** (marked to mid): $-2.29 on 6 fills, $37 traded.
- **Net:** $9.60, pessimistic $2.90. That is about $38 per day (pessimistic $12).
- **Hours with a positive net:** 6 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 0 | 1.63 | 0.00 | 1.63 | 0.74 | +nan | 0 |
| 20261223/17 | 5 | 1 | 1.96 | 0.04 | 2.00 | 0.89 | +0.50 | 2 |
| 20261223/18 | 5 | 0 | 2.56 | 0.00 | 2.56 | 0.74 | +nan | 2 |
| 20261223/19 | 5 | 0 | 2.31 | -0.11 | 2.20 | 1.08 | +nan | 2 |
| 20261223/19 | 4 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 2 |
| 20261223/20 | 4 | 0 | 1.56 | 0.00 | 1.56 | 0.72 | +nan | 2 |
| 20261223/21 | 4 | 5 | 1.80 | -2.22 | -0.42 | -1.30 | -7.50 | 33 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.87 | -2.14 | -0.27 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.01 | 0.00 | 0.01 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.09 | 0.00 | 0.09 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.29 | 0.00 | 0.29 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.38 | 0.00 | 0.38 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.49 | 0.00 | 0.49 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.58 | 0.00 | 0.58 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.64 | 0.00 | 0.64 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.74 | 0.00 | 0.74 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.84 | 0.00 | 0.84 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.90 | 0.00 | 0.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.52 | -0.07 | 2.45 |