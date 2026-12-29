# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 146 (125.8 h of data).
- **Reward:** $212.95 (pessimistic $83.96, optimistic $240.83).
- **Fill PnL** (marked to mid): $-68.02 on 42 fills, $375 traded.
- **Net:** $144.94, pessimistic $15.94. That is about $28 per day (pessimistic $3).
- **Hours with a positive net:** 135 of 146.

- **Open inventory now:** $0.00 across 0 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $144.94, pessimistic $15.94. Inventory at liquidation $0.00 against $0.00 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +28.99% (pessimistic +3.19%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $36.46 (pessimistic $13.14, optimistic $34.66).
- **Fill PnL** (marked to mid): $-1.24 on 1 fills, $6 traded.
- **Net:** $35.22, pessimistic $11.90. That is about $41 per day (pessimistic $14).
- **Hours with a positive net:** 23 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/14 | 5 | 0 | 1.69 | 0.00 | 1.69 | 0.85 | +nan | 0 |
| 20261227/15 | 5 | 0 | 0.43 | 0.00 | 0.43 | 0.18 | +nan | 0 |
| 20261227/15 | 5 | 0 | 0.22 | 0.00 | 0.22 | 0.09 | +nan | 0 |
| 20261227/16 | 5 | 0 | 2.77 | 0.00 | 2.77 | 0.83 | +nan | 0 |
| 20261227/17 | 5 | 0 | 2.96 | 0.00 | 2.96 | 0.59 | +nan | 0 |
| 20261227/18 | 5 | 0 | 2.64 | 0.00 | 2.64 | 0.71 | +nan | 0 |
| 20261227/19 | 5 | 0 | 0.96 | 0.00 | 0.96 | 0.31 | +nan | 0 |
| 20261227/20 | 5 | 0 | 1.42 | 0.00 | 1.42 | 0.35 | +nan | 0 |
| 20261227/20 | 5 | 0 | 0.61 | 0.00 | 0.61 | 0.08 | +nan | 0 |
| 20261227/21 | 5 | 0 | 1.90 | 0.00 | 1.90 | 0.32 | +nan | 0 |
| 20261227/22 | 5 | 0 | 2.36 | 0.00 | 2.36 | 0.46 | +nan | 0 |
| 20261227/23 | 5 | 0 | 3.17 | 0.00 | 3.17 | 0.51 | +nan | 0 |
| 20261228/00 | 5 | 0 | 1.65 | 0.00 | 1.65 | 0.38 | +nan | 0 |
| 20261228/01 | 5 | 0 | 1.41 | 0.00 | 1.41 | 0.43 | +nan | 0 |
| 20261228/02 | 5 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 0 |
| 20261228/08 | 5 | 0 | 0.49 | 0.00 | 0.49 | 0.20 | +nan | 0 |
| 20261228/09 | 5 | 0 | 1.09 | 0.00 | 1.09 | 0.36 | +nan | 0 |
| 20261228/10 | 5 | 0 | 1.55 | 0.00 | 1.55 | 0.61 | +nan | 0 |
| 20261228/11 | 5 | 0 | 1.43 | 0.00 | 1.43 | 0.42 | +nan | 0 |
| 20261228/12 | 5 | 0 | 1.89 | 0.00 | 1.89 | 0.40 | +nan | 0 |
| 20261228/13 | 5 | 0 | 0.94 | 0.00 | 0.94 | 0.39 | +nan | 0 |
| 20261228/13 | 5 | 0 | 0.14 | 0.00 | 0.14 | 0.04 | +nan | 0 |
| 20261228/14 | 5 | 0 | 0.91 | 0.00 | 0.91 | 0.27 | +nan | 0 |
| 20261228/15 | 5 | 0 | 1.13 | 0.00 | 1.13 | 0.44 | +nan | 0 |
| 20261228/16 | 5 | 0 | 2.26 | 0.00 | 2.26 | 0.92 | +nan | 0 |
| 20261228/17 | 5 | 0 | 1.05 | 0.00 | 1.05 | 0.40 | +nan | 0 |
| 20261228/18 | 5 | 0 | 1.57 | 0.00 | 1.57 | 0.69 | +nan | 0 |
| 20261228/19 | 5 | 0 | 0.09 | 0.00 | 0.09 | 0.04 | +nan | 0 |
| 20261228/19 | 5 | 0 | 2.35 | 0.00 | 2.35 | 1.65 | +nan | 0 |
| 20261228/20 | 5 | 0 | 1.77 | 0.00 | 1.77 | 1.22 | +nan | 0 |
| 20261228/21 | 5 | 0 | 1.16 | 0.00 | 1.16 | 0.60 | +nan | 0 |
| 20261228/22 | 5 | 0 | 0.95 | 0.00 | 0.95 | 0.45 | +nan | 0 |
| 20261228/23 | 5 | 0 | 1.13 | 0.00 | 1.13 | 0.44 | +nan | 0 |
| 20261229/00 | 5 | 0 | 0.44 | 0.00 | 0.44 | 0.20 | +nan | 0 |
| 20261229/00 | 5 | 0 | 0.84 | 0.00 | 0.84 | 0.38 | +nan | 0 |
| 20261229/01 | 5 | 1 | 2.25 | -0.08 | 2.17 | 0.41 | -2.00 | 6 |
| 20261229/02 | 4 | 0 | 1.64 | -0.25 | 1.39 | 0.09 | +nan | 6 |
| 20261229/03 | 5 | 0 | 2.69 | 0.12 | 2.82 | 0.86 | +nan | 6 |
| 20261229/04 | 5 | 0 | 1.38 | -0.08 | 1.30 | 0.50 | +nan | 6 |
| 20261229/05 | 5 | 0 | 3.90 | -0.17 | 3.73 | 0.98 | +nan | 5 |
| 20261229/05 | 4 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 5 |
| 20261229/06 | 0 | 0 | 0.00 | -0.78 | -0.78 | -0.78 | +nan | 0 |
| 20261229/06 | 5 | 0 | 0.46 | 0.00 | 0.46 | 0.18 | +nan | 0 |
| 20261229/07 | 5 | 0 | 0.83 | 0.00 | 0.83 | 0.36 | +nan | 0 |
| 20261229/08 | 5 | 0 | 3.22 | 0.00 | 3.22 | 0.83 | +nan | 0 |
| 20261229/09 | 5 | 0 | 2.40 | 0.00 | 2.40 | 0.47 | +nan | 0 |
| 20261229/10 | 5 | 0 | 3.80 | 0.00 | 3.80 | 0.90 | +nan | 0 |
| 20261229/11 | 5 | 0 | 0.28 | 0.00 | 0.28 | 0.13 | +nan | 0 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.50 | -8.40 | -4.90 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.65 | -7.85 | -4.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.15 | -4.50 | -3.35 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.09 | -5.62 | -0.53 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 6.17 | 0.00 | 6.17 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 6.27 | 0.00 | 6.27 |
| Will Raphaël Glucksmann win the most votes in the first round of the 2027 French | 6.31 | 0.00 | 6.31 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 5.44 | 0.89 | 6.34 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.67 | 0.00 | 6.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.02 | 0.13 | 7.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 8.67 | 0.00 | 8.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 21.46 | 9.37 | 30.83 |