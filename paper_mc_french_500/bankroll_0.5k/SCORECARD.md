# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 224 (193.9 h of data).
- **Reward:** $310.53 (pessimistic $127.92, optimistic $362.72).
- **Fill PnL** (marked to mid): $-138.68 on 71 fills, $793 traded.
- **Net:** $171.84, pessimistic $-10.76. That is about $21 per day (pessimistic $-1).
- **Hours with a positive net:** 205 of 224.

- **Open inventory now:** $0.00 across 0 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $171.84, pessimistic $-10.76. Inventory at liquidation $0.00 against $0.00 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +34.37% (pessimistic -2.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.7 h of data).
- **Reward:** $34.73 (pessimistic $14.20, optimistic $39.71).
- **Fill PnL** (marked to mid): $-0.81 on 0 fills, $0 traded.
- **Net:** $33.92, pessimistic $13.39. That is about $41 per day (pessimistic $16).
- **Hours with a positive net:** 24 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/21 | 3 | 0 | 1.06 | 0.00 | 1.06 | 0.40 | +nan | 49 |
| 20261231/21 | 1 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 49 |
| 20261231/22 | 3 | 0 | 3.17 | -0.81 | 2.36 | -0.31 | +nan | 0 |
| 20261231/23 | 5 | 0 | 2.39 | 0.00 | 2.39 | 0.93 | +nan | 0 |
| 20270101/00 | 4 | 0 | 1.09 | 0.00 | 1.09 | 0.51 | +nan | 0 |
| 20270101/01 | 5 | 0 | 1.75 | 0.00 | 1.75 | 0.81 | +nan | 0 |
| 20270101/02 | 5 | 0 | 3.65 | 0.00 | 3.65 | 0.70 | +nan | 0 |
| 20270101/03 | 5 | 0 | 0.61 | 0.00 | 0.61 | 0.28 | +nan | 0 |
| 20270101/09 | 2 | 0 | 0.04 | 0.00 | 0.04 | 0.01 | +nan | 0 |
| 20270101/10 | 5 | 0 | 1.85 | 0.00 | 1.85 | 0.72 | +nan | 0 |
| 20270101/11 | 5 | 0 | 2.75 | 0.00 | 2.75 | 1.31 | +nan | 0 |
| 20270101/12 | 5 | 0 | 2.59 | 0.00 | 2.59 | 1.14 | +nan | 0 |
| 20270101/13 | 5 | 0 | 1.34 | 0.00 | 1.34 | 0.64 | +nan | 0 |
| 20270101/14 | 5 | 0 | 1.25 | 0.00 | 1.25 | 0.61 | +nan | 0 |
| 20270101/15 | 3 | 0 | 0.20 | 0.00 | 0.20 | 0.07 | +nan | 0 |
| 20270101/15 | 2 | 0 | 0.26 | 0.00 | 0.26 | 0.11 | +nan | 0 |
| 20270101/16 | 5 | 0 | 2.45 | 0.00 | 2.45 | 1.55 | +nan | 0 |
| 20270101/17 | 4 | 0 | 1.53 | 0.00 | 1.53 | 0.76 | +nan | 0 |
| 20270101/18 | 3 | 0 | 0.56 | 0.00 | 0.56 | 0.22 | +nan | 0 |
| 20270101/19 | 5 | 0 | 2.07 | 0.00 | 2.07 | 1.09 | +nan | 0 |
| 20270101/20 | 4 | 0 | 0.68 | 0.00 | 0.68 | 0.32 | +nan | 0 |
| 20270101/20 | 5 | 0 | 0.59 | 0.00 | 0.59 | 0.30 | +nan | 0 |
| 20270101/21 | 5 | 0 | 1.21 | 0.00 | 1.21 | 0.53 | +nan | 0 |
| 20270101/22 | 5 | 0 | 1.65 | 0.00 | 1.65 | 0.68 | +nan | 0 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.26 | -28.40 | -22.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.13 | -7.43 | -6.30 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.92 | -10.50 | -5.58 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.65 | -7.85 | -4.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.15 | -4.50 | -3.35 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.79 | -7.23 | -1.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 9.67 | -2.61 | 7.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.30 | 0.13 | 7.43 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.52 | 0.00 | 7.52 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.59 | 0.00 | 7.59 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 8.07 | 0.00 | 8.07 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 8.14 | 0.00 | 8.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 8.67 | 0.00 | 8.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 39.68 | 9.37 | 49.06 |