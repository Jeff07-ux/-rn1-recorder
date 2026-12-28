# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 130 (112.3 h of data).
- **Reward:** $187.69 (pessimistic $76.78, optimistic $219.98).
- **Fill PnL** (marked to mid): $-66.78 on 41 fills, $370 traded.
- **Net:** $120.92, pessimistic $10.00. That is about $26 per day (pessimistic $2).
- **Hours with a positive net:** 120 of 130.

- **Open inventory now:** $0.00 across 0 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $120.92, pessimistic $10.00. Inventory at liquidation $0.00 against $0.00 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +24.18% (pessimistic +2.00%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $31.88 (pessimistic $11.28, optimistic $31.27).
- **Fill PnL** (marked to mid): $0.00 on 0 fills, $0 traded.
- **Net:** $31.88, pessimistic $11.28. That is about $37 per day (pessimistic $13).
- **Hours with a positive net:** 24 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/00 | 5 | 0 | 1.09 | 0.00 | 1.09 | 0.34 | +nan | 0 |
| 20261227/01 | 5 | 0 | 2.22 | 0.00 | 2.22 | 0.58 | +nan | 0 |
| 20261227/02 | 5 | 0 | 3.04 | 0.00 | 3.04 | 1.23 | +nan | 0 |
| 20261227/03 | 5 | 0 | 1.54 | 0.00 | 1.54 | 0.49 | +nan | 0 |
| 20261227/04 | 5 | 0 | 1.18 | 0.00 | 1.18 | 0.17 | +nan | 0 |
| 20261227/04 | 5 | 0 | 0.40 | 0.00 | 0.40 | 0.16 | +nan | 0 |
| 20261227/05 | 5 | 0 | 1.79 | 0.00 | 1.79 | 0.86 | +nan | 0 |
| 20261227/06 | 5 | 0 | 2.26 | 0.00 | 2.26 | 0.64 | +nan | 0 |
| 20261227/07 | 5 | 0 | 3.16 | 0.00 | 3.16 | 0.71 | +nan | 0 |
| 20261227/08 | 5 | 0 | 1.22 | 0.00 | 1.22 | 0.18 | +nan | 0 |
| 20261227/09 | 5 | 0 | 2.34 | 0.00 | 2.34 | 0.31 | +nan | 0 |
| 20261227/09 | 5 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 0 |
| 20261227/10 | 5 | 0 | 2.02 | 0.00 | 2.02 | 0.94 | +nan | 0 |
| 20261227/11 | 5 | 0 | 0.76 | 0.00 | 0.76 | 0.24 | +nan | 0 |
| 20261227/12 | 5 | 0 | 1.87 | 0.00 | 1.87 | 0.55 | +nan | 0 |
| 20261227/13 | 5 | 0 | 1.70 | 0.00 | 1.70 | 0.83 | +nan | 0 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.40 | -8.40 | -5.00 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.65 | -7.85 | -4.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.15 | -4.50 | -3.35 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.49 | -5.62 | -3.13 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.44 | 0.00 | 5.44 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 6.17 | 0.00 | 6.17 |
| Will Raphaël Glucksmann win the most votes in the first round of the 2027 French | 6.31 | 0.00 | 6.31 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 5.44 | 0.89 | 6.34 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.60 | 0.00 | 6.60 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.55 | 0.13 | 6.69 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 8.67 | 0.00 | 8.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 19.71 | 9.37 | 29.08 |