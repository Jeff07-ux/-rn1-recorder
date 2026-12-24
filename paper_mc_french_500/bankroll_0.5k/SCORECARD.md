# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 20 (17.1 h of data).
- **Reward:** $26.33 (pessimistic $10.97, optimistic $31.88).
- **Fill PnL** (marked to mid): $-43.93 on 12 fills, $125 traded.
- **Net:** $-17.60, pessimistic $-32.96. That is about $-25 per day (pessimistic $-46).
- **Hours with a positive net:** 17 of 20.

- **Open inventory now:** $78.77 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-29.59, pessimistic $-44.95. Inventory at liquidation $66.78 against $78.77 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -3.52% (pessimistic -6.59%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 20 (17.1 h of data).
- **Reward:** $26.33 (pessimistic $10.97, optimistic $31.88).
- **Fill PnL** (marked to mid): $-43.93 on 12 fills, $125 traded.
- **Net:** $-17.60, pessimistic $-32.96. That is about $-25 per day (pessimistic $-46).
- **Hours with a positive net:** 17 of 20.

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
| 20261224/01 | 4 | 0 | 1.57 | -0.24 | 1.33 | 0.65 | +nan | 33 |
| 20261224/02 | 4 | 0 | 0.99 | 0.00 | 0.99 | 0.42 | +nan | 33 |
| 20261224/03 | 4 | 0 | 1.75 | 0.00 | 1.75 | 0.39 | +nan | 33 |
| 20261224/04 | 4 | 0 | 0.37 | 0.00 | 0.37 | 0.16 | +nan | 33 |
| 20261224/05 | 5 | 0 | 0.66 | -4.76 | -4.10 | -4.57 | +nan | 28 |
| 20261224/06 | 5 | 0 | 0.92 | 0.00 | 0.92 | 0.20 | +nan | 28 |
| 20261224/10 | 4 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 28 |
| 20261224/11 | 4 | 2 | 0.90 | -36.87 | -35.97 | -36.50 | -8.50 | 62 |
| 20261224/12 | 4 | 4 | 2.79 | 0.00 | 2.79 | 1.06 | -0.50 | 79 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.93 | -9.00 | -7.07 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.07 | 0.00 | 1.07 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 1.10 | 0.00 | 1.10 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.17 | 0.00 | 1.17 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.22 | 0.00 | 1.22 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.36 | 0.00 | 1.36 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.23 | -0.00 | 2.23 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.52 | -0.07 | 2.45 |