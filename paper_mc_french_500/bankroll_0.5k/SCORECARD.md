# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 164 (141.9 h of data).
- **Reward:** $236.41 (pessimistic $94.55, optimistic $269.29).
- **Fill PnL** (marked to mid): $-67.42 on 47 fills, $397 traded.
- **Net:** $169.00, pessimistic $27.14. That is about $29 per day (pessimistic $5).
- **Hours with a positive net:** 153 of 164.

- **Open inventory now:** $1.33 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $168.92, pessimistic $27.06. Inventory at liquidation $1.25 against $1.33 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +33.80% (pessimistic +5.43%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.5 h of data).
- **Reward:** $34.44 (pessimistic $13.46, optimistic $37.37).
- **Fill PnL** (marked to mid): $0.60 on 5 fills, $21 traded.
- **Net:** $35.04, pessimistic $14.06. That is about $39 per day (pessimistic $16).
- **Hours with a positive net:** 24 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261229/18 | 5 | 0 | 1.26 | 0.00 | 1.26 | 0.53 | +nan | 0 |
| 20261229/19 | 5 | 0 | 1.45 | 0.00 | 1.45 | 0.56 | +nan | 0 |
| 20261229/20 | 5 | 0 | 2.79 | 0.00 | 2.79 | 1.13 | +nan | 0 |
| 20261229/21 | 5 | 0 | 1.64 | 0.00 | 1.64 | 0.58 | +nan | 0 |
| 20261229/22 | 5 | 0 | 1.01 | 0.00 | 1.01 | 0.37 | +nan | 0 |
| 20261229/23 | 5 | 0 | 0.69 | 0.00 | 0.69 | 0.27 | +nan | 0 |
| 20261229/23 | 5 | 0 | 0.09 | 0.00 | 0.09 | 0.03 | +nan | 0 |
| 20261230/00 | 5 | 2 | 1.46 | -0.20 | 1.26 | 0.37 | -1.50 | 3 |
| 20261230/01 | 5 | 0 | 3.45 | 0.00 | 3.45 | 2.27 | +nan | 3 |
| 20261230/02 | 4 | 0 | 0.36 | 0.00 | 0.36 | 0.12 | +nan | 3 |
| 20261230/03 | 4 | 0 | 1.33 | 0.00 | 1.33 | 0.59 | +nan | 3 |
| 20261230/04 | 5 | 0 | 1.21 | 0.25 | 1.46 | 0.75 | +nan | 3 |
| 20261230/04 | 4 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 3 |
| 20261230/05 | 4 | 0 | 1.17 | -0.05 | 1.12 | 0.47 | +nan | 3 |
| 20261230/06 | 5 | 0 | 1.91 | -0.20 | 1.71 | 0.85 | +nan | 3 |
| 20261230/07 | 4 | 0 | 1.21 | 0.00 | 1.21 | 0.48 | +nan | 3 |
| 20261230/08 | 5 | 0 | 1.25 | 0.15 | 1.40 | 0.71 | +nan | 3 |
| 20261230/09 | 4 | 3 | 1.17 | 0.65 | 1.82 | 1.11 | +2.04 | 1 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.65 | -7.85 | -4.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.15 | -4.50 | -3.35 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.69 | -8.40 | -2.71 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.19 | 0.00 | 6.19 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 6.27 | 0.00 | 6.27 |
| Will Raphaël Glucksmann win the most votes in the first round of the 2027 French | 6.31 | 0.00 | 6.31 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.67 | 0.00 | 6.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.02 | 0.13 | 7.15 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 6.77 | 0.89 | 7.66 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 8.67 | 0.00 | 8.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 25.79 | 9.37 | 35.17 |