# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 11 (9.5 h of data).
- **Reward:** $16.36 (pessimistic $7.26, optimistic $21.70).
- **Fill PnL** (marked to mid): $-2.05 on 6 fills, $37 traded.
- **Net:** $14.31, pessimistic $5.21. That is about $36 per day (pessimistic $13).
- **Hours with a positive net:** 10 of 11.

- **Open inventory now:** $32.88 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $13.55, pessimistic $4.45. Inventory at liquidation $32.12 against $32.88 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.86% (pessimistic +1.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 11 (9.5 h of data).
- **Reward:** $16.36 (pessimistic $7.26, optimistic $21.70).
- **Fill PnL** (marked to mid): $-2.05 on 6 fills, $37 traded.
- **Net:** $14.31, pessimistic $5.21. That is about $36 per day (pessimistic $13).
- **Hours with a positive net:** 10 of 11.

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
| 20261223/22 | 4 | 0 | 0.89 | 0.00 | 0.89 | 0.43 | +nan | 33 |
| 20261223/23 | 4 | 0 | 1.82 | 0.00 | 1.82 | 0.83 | +nan | 33 |
| 20261224/00 | 5 | 0 | 1.26 | 0.24 | 1.50 | 0.88 | +nan | 33 |
| 20261224/01 | 4 | 0 | 0.51 | 0.00 | 0.51 | 0.16 | +nan | 33 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.01 | 0.00 | 0.01 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.09 | 0.00 | 0.09 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.10 | 0.00 | 0.10 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.11 | 0.00 | 0.11 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.15 | 0.00 | 0.15 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.74 | 0.00 | 0.74 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 2.82 | -1.91 | 0.91 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.03 | 0.00 | 1.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.07 | 0.00 | 1.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.09 | 0.00 | 1.09 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.37 | 0.00 | 1.37 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.52 | -0.07 | 2.45 |