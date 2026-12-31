# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 200 (174.1 h of data).
- **Reward:** $275.80 (pessimistic $113.72, optimistic $323.00).
- **Fill PnL** (marked to mid): $-137.88 on 71 fills, $793 traded.
- **Net:** $137.92, pessimistic $-24.16. That is about $19 per day (pessimistic $-3).
- **Hours with a positive net:** 181 of 200.

- **Open inventory now:** $49.34 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $137.12, pessimistic $-24.96. Inventory at liquidation $48.54 against $49.34 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +27.58% (pessimistic -4.83%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $30.13 (pessimistic $15.21, optimistic $42.07).
- **Fill PnL** (marked to mid): $-18.89 on 16 fills, $252 traded.
- **Net:** $11.24, pessimistic $-3.67. That is about $13 per day (pessimistic $-4).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/12 | 4 | 0 | 1.34 | -0.58 | 0.76 | 0.17 | +nan | 0 |
| 20261231/13 | 5 | 0 | 2.55 | 0.00 | 2.55 | 1.29 | +nan | 0 |
| 20261231/14 | 5 | 0 | 1.71 | 0.00 | 1.71 | 0.83 | +nan | 0 |
| 20261231/15 | 5 | 0 | 1.28 | 0.00 | 1.28 | 0.56 | +nan | 0 |
| 20261231/16 | 5 | 0 | 0.48 | 0.00 | 0.48 | 0.19 | +nan | 0 |
| 20261231/16 | 5 | 0 | 0.80 | 0.00 | 0.80 | 0.35 | +nan | 0 |
| 20261231/17 | 5 | 0 | 3.14 | 0.00 | 3.14 | 1.58 | +nan | 0 |
| 20261231/18 | 3 | 0 | 0.47 | 0.00 | 0.47 | 0.21 | +nan | 0 |
| 20261231/19 | 5 | 0 | 1.03 | 0.00 | 1.03 | 0.51 | +nan | 0 |
| 20261231/20 | 5 | 2 | 1.84 | -7.43 | -5.59 | -6.58 | -6.32 | 49 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.26 | -28.40 | -22.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.13 | -7.43 | -6.30 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.74 | -10.50 | -5.76 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.65 | -7.85 | -4.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.15 | -4.50 | -3.35 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.79 | -7.23 | -1.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.19 | 0.00 | 6.19 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 6.27 | 0.00 | 6.27 |
| Will Raphaël Glucksmann win the most votes in the first round of the 2027 French | 6.31 | 0.00 | 6.31 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.52 | 0.00 | 6.52 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.67 | 0.00 | 6.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.30 | 0.13 | 7.43 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 8.67 | 0.00 | 8.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 33.89 | 9.37 | 43.26 |