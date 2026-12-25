# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 34 (29.2 h of data).
- **Reward:** $47.29 (pessimistic $19.98, optimistic $58.13).
- **Fill PnL** (marked to mid): $-52.23 on 33 fills, $257 traded.
- **Net:** $-4.94, pessimistic $-32.24. That is about $-4 per day (pessimistic $-26).
- **Hours with a positive net:** 28 of 34.

- **Open inventory now:** $24.17 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-13.87, pessimistic $-41.17. Inventory at liquidation $15.24 against $24.17 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.99% (pessimistic -6.45%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $31.44 (pessimistic $12.89, optimistic $36.94).
- **Fill PnL** (marked to mid): $-50.17 on 27 fills, $220 traded.
- **Net:** $-18.73, pessimistic $-37.29. That is about $-22 per day (pessimistic $-44).
- **Hours with a positive net:** 19 of 24.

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
| 20261224/13 | 5 | 10 | 2.34 | -0.11 | 2.24 | 0.63 | +0.08 | 118 |
| 20261224/14 | 4 | 3 | 2.55 | 2.00 | 4.55 | 2.62 | -5.50 | 57 |
| 20261224/15 | 4 | 8 | 2.47 | -8.25 | -5.78 | -6.97 | -3.07 | 85 |
| 20261224/16 | 4 | 0 | 0.17 | 0.00 | 0.17 | 0.08 | +nan | 85 |
| 20261224/16 | 4 | 0 | 0.52 | 0.00 | 0.52 | 0.19 | +nan | 85 |
| 20261224/17 | 5 | 0 | 2.46 | -6.38 | -3.92 | -5.14 | +nan | 20 |
| 20261224/18 | 5 | 0 | 1.85 | 0.00 | 1.85 | 0.93 | +nan | 20 |
| 20261224/19 | 4 | 0 | 0.80 | 0.00 | 0.80 | 0.33 | +nan | 20 |
| 20261224/20 | 4 | 0 | 1.08 | 0.00 | 1.08 | 0.52 | +nan | 20 |
| 20261224/21 | 5 | 0 | 0.43 | -2.96 | -2.53 | -2.78 | +nan | 17 |
| 20261224/21 | 5 | 0 | 0.21 | 0.00 | 0.21 | 0.08 | +nan | 17 |
| 20261224/22 | 4 | 0 | 1.47 | 0.00 | 1.47 | 0.61 | +nan | 17 |
| 20261224/23 | 4 | 0 | 2.11 | 7.40 | 9.51 | 7.97 | +nan | 24 |
| 20261225/00 | 4 | 0 | 2.50 | 0.00 | 2.50 | 1.62 | +nan | 24 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.63 | -8.40 | -5.77 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.21 | -7.85 | -4.64 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.09 | 0.00 | 0.09 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.54 | 0.00 | 1.54 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.64 | 0.00 | 1.64 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.78 | 0.00 | 1.78 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.92 | 0.89 | 1.81 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.84 | 0.00 | 1.84 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.41 | 0.00 | 2.41 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.52 | -0.07 | 2.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.03 | 7.40 | 11.43 |