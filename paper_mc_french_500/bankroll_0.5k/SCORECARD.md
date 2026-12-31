# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 190 (165.0 h of data).
- **Reward:** $261.16 (pessimistic $106.62, optimistic $302.85).
- **Fill PnL** (marked to mid): $-129.87 on 69 fills, $717 traded.
- **Net:** $131.30, pessimistic $-23.25. That is about $19 per day (pessimistic $-3).
- **Hours with a positive net:** 172 of 190.

- **Open inventory now:** $18.85 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $130.72, pessimistic $-23.83. Inventory at liquidation $18.27 against $18.85 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +26.26% (pessimistic -4.65%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (22.1 h of data).
- **Reward:** $24.06 (pessimistic $11.74, optimistic $32.59).
- **Fill PnL** (marked to mid): $-62.59 on 22 fills, $320 traded.
- **Net:** $-38.53, pessimistic $-50.84. That is about $-42 per day (pessimistic $-55).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261230/10 | 4 | 0 | 0.17 | 0.14 | 0.31 | 0.20 | +nan | 1 |
| 20261230/10 | 4 | 0 | 0.52 | 0.00 | 0.52 | 0.25 | +nan | 1 |
| 20261230/11 | 4 | 5 | 0.97 | -38.98 | -38.01 | -38.55 | -10.32 | 71 |
| 20261230/12 | 5 | 3 | 2.28 | 8.35 | 10.64 | 9.37 | +3.52 | 114 |
| 20261230/13 | 5 | 0 | 1.86 | -3.27 | -1.41 | -2.48 | +nan | 111 |
| 20261230/14 | 2 | 0 | 0.42 | 0.00 | 0.42 | 0.17 | +nan | 111 |
| 20261230/15 | 1 | 0 | 0.42 | 0.00 | 0.42 | 0.17 | +nan | 111 |
| 20261230/16 | 0 | 0 | 0.00 | -17.80 | -17.80 | -17.80 | +nan | 0 |
| 20261230/17 | 2 | 0 | 0.37 | 0.00 | 0.37 | 0.12 | +nan | 0 |
| 20261230/18 | 1 | 0 | 0.56 | 0.00 | 0.56 | 0.21 | +nan | 0 |
| 20261230/19 | 2 | 0 | 0.27 | 0.00 | 0.27 | 0.11 | +nan | 0 |
| 20261230/20 | 2 | 0 | 1.41 | 0.00 | 1.41 | 0.61 | +nan | 0 |
| 20261230/21 | 2 | 4 | 0.19 | -3.50 | -3.31 | -3.41 | -3.00 | 80 |
| 20261231/00 | 1 | 0 | 0.04 | 0.00 | 0.04 | 0.01 | +nan | 80 |
| 20261231/01 | 3 | 0 | 1.63 | -1.50 | 0.13 | -0.66 | +nan | 0 |
| 20261231/02 | 3 | 0 | 0.94 | 0.00 | 0.94 | 0.50 | +nan | 0 |
| 20261231/03 | 4 | 3 | 1.25 | 2.00 | 3.25 | 2.57 | +3.00 | 17 |
| 20261231/04 | 4 | 0 | 1.29 | 0.00 | 1.29 | 0.66 | +nan | 17 |
| 20261231/05 | 3 | 0 | 1.20 | 0.00 | 1.20 | 0.57 | +nan | 17 |
| 20261231/05 | 2 | 3 | 0.33 | -1.27 | -0.95 | -1.11 | -1.50 | 43 |
| 20261231/06 | 2 | 0 | 0.54 | -4.67 | -4.13 | -4.44 | +nan | 22 |
| 20261231/07 | 4 | 0 | 0.62 | 1.02 | 1.64 | 1.29 | +nan | 23 |
| 20261231/08 | 5 | 0 | 1.60 | 0.26 | 1.85 | 1.05 | +nan | 23 |
| 20261231/09 | 5 | 4 | 1.94 | -5.53 | -3.59 | -4.62 | -6.50 | 17 |
| 20261231/10 | 5 | 0 | 1.65 | 2.32 | 3.97 | 3.27 | +nan | 19 |
| 20261231/11 | 4 | 0 | 2.27 | 0.00 | 2.27 | 1.55 | +nan | 19 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.26 | -28.40 | -22.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.74 | -10.50 | -5.76 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.65 | -7.85 | -4.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.15 | -4.50 | -3.35 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.79 | -7.23 | -1.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.01 | 0.00 | 0.01 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 6.17 | 0.00 | 6.17 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.19 | 0.00 | 6.19 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 6.27 | 0.00 | 6.27 |
| Will Raphaël Glucksmann win the most votes in the first round of the 2027 French | 6.31 | 0.00 | 6.31 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.67 | 0.00 | 6.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.02 | 0.13 | 7.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 8.67 | 0.00 | 8.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 29.62 | 9.37 | 38.99 |