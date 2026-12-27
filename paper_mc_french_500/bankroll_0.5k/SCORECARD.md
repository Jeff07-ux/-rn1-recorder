# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 104 (90.0 h of data).
- **Reward:** $153.43 (pessimistic $64.84, optimistic $186.69).
- **Fill PnL** (marked to mid): $-66.78 on 41 fills, $370 traded.
- **Net:** $86.65, pessimistic $-1.94. That is about $23 per day (pessimistic $-1).
- **Hours with a positive net:** 94 of 104.

- **Open inventory now:** $0.00 across 0 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $86.65, pessimistic $-1.94. Inventory at liquidation $0.00 against $0.00 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +17.33% (pessimistic -0.39%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $41.03 (pessimistic $13.21, optimistic $38.29).
- **Fill PnL** (marked to mid): $0.00 on 0 fills, $0 traded.
- **Net:** $41.03, pessimistic $13.21. That is about $48 per day (pessimistic $15).
- **Hours with a positive net:** 24 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/23 | 4 | 0 | 1.40 | -0.08 | 1.31 | 0.51 | +nan | 0 |
| 20261226/00 | 5 | 0 | 2.26 | 0.00 | 2.26 | 1.05 | +nan | 0 |
| 20261226/01 | 5 | 0 | 1.32 | 0.00 | 1.32 | 0.50 | +nan | 0 |
| 20261226/02 | 5 | 0 | 0.48 | 0.00 | 0.48 | 0.18 | +nan | 0 |
| 20261226/03 | 5 | 0 | 1.75 | 0.00 | 1.75 | 0.81 | +nan | 0 |
| 20261226/04 | 4 | 0 | 0.51 | 0.00 | 0.51 | 0.27 | +nan | 0 |
| 20261226/04 | 5 | 5 | 0.77 | -5.62 | -4.85 | -5.36 | -3.34 | 19 |
| 20261226/05 | 4 | 0 | 2.76 | 0.00 | 2.76 | 0.90 | +nan | 19 |
| 20261226/06 | 4 | 0 | 1.37 | 0.00 | 1.37 | 1.04 | +nan | 19 |
| 20261226/07 | 4 | 2 | 2.70 | -4.50 | -1.80 | -3.11 | -4.00 | 101 |
| 20261226/08 | 3 | 0 | 1.58 | 0.00 | 1.58 | 0.55 | +nan | 101 |
| 20261226/09 | 3 | 0 | 0.08 | 0.00 | 0.08 | 0.03 | +nan | 101 |
| 20261226/09 | 3 | 0 | 0.11 | 0.00 | 0.11 | 0.05 | +nan | 101 |
| 20261226/10 | 3 | 0 | 3.42 | -4.06 | -0.64 | -1.96 | +nan | 0 |
| 20261226/11 | 5 | 0 | 1.80 | 0.00 | 1.80 | 0.77 | +nan | 0 |
| 20261226/12 | 5 | 0 | 2.05 | 0.00 | 2.05 | 0.88 | +nan | 0 |
| 20261226/13 | 5 | 0 | 1.01 | 0.00 | 1.01 | 0.47 | +nan | 0 |
| 20261226/14 | 5 | 0 | 1.37 | 0.00 | 1.37 | 0.68 | +nan | 0 |
| 20261226/15 | 5 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 0 |
| 20261226/15 | 5 | 0 | 1.03 | 0.00 | 1.03 | 0.46 | +nan | 0 |
| 20261226/16 | 5 | 0 | 1.61 | 0.00 | 1.61 | 0.79 | +nan | 0 |
| 20261226/17 | 5 | 0 | 2.12 | 0.00 | 2.12 | 1.04 | +nan | 0 |
| 20261226/18 | 5 | 0 | 2.24 | 0.00 | 2.24 | 1.19 | +nan | 0 |
| 20261226/19 | 5 | 0 | 1.82 | 0.00 | 1.82 | 0.87 | +nan | 0 |
| 20261226/20 | 5 | 0 | 1.80 | 0.00 | 1.80 | 1.09 | +nan | 0 |
| 20261226/23 | 5 | 0 | 1.92 | 0.00 | 1.92 | 0.60 | +nan | 0 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.27 | -8.40 | -5.13 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.65 | -7.85 | -4.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.90 | -5.62 | -3.71 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.15 | -4.50 | -3.35 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.44 | 0.00 | 4.44 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.94 | 0.00 | 4.94 |
| Will Raphaël Glucksmann win the most votes in the first round of the 2027 French | 5.84 | 0.00 | 5.84 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 5.44 | 0.89 | 6.34 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.29 | 0.13 | 6.42 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.57 | 0.00 | 6.57 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 8.67 | 0.00 | 8.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 17.81 | 9.37 | 27.18 |