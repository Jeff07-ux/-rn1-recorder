# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 66 (57.1 h of data).
- **Reward:** $92.09 (pessimistic $41.73, optimistic $119.72).
- **Fill PnL** (marked to mid): $-62.72 on 41 fills, $370 traded.
- **Net:** $29.37, pessimistic $-20.99. That is about $12 per day (pessimistic $-9).
- **Hours with a positive net:** 57 of 66.

- **Open inventory now:** $100.87 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $25.31, pessimistic $-25.05. Inventory at liquidation $96.81 against $100.87 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +5.87% (pessimistic -4.20%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $34.45 (pessimistic $16.66, optimistic $46.57).
- **Fill PnL** (marked to mid): $-10.00 on 8 fills, $112 traded.
- **Net:** $24.46, pessimistic $6.66. That is about $28 per day (pessimistic $8).
- **Hours with a positive net:** 22 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261225/01 | 5 | 0 | 1.07 | 2.96 | 4.03 | 3.51 | +nan | 27 |
| 20261225/02 | 5 | 0 | 1.74 | -0.99 | 0.75 | 0.01 | +nan | 26 |
| 20261225/03 | 4 | 0 | 0.10 | 0.00 | 0.10 | 0.05 | +nan | 26 |
| 20261225/03 | 4 | 0 | 1.19 | 0.00 | 1.19 | 0.53 | +nan | 26 |
| 20261225/04 | 4 | 0 | 1.92 | -2.47 | -0.54 | -1.40 | +nan | 0 |
| 20261225/05 | 5 | 0 | 1.89 | 0.00 | 1.89 | 0.88 | +nan | 0 |
| 20261225/06 | 5 | 0 | 0.76 | 0.00 | 0.76 | 0.33 | +nan | 0 |
| 20261225/07 | 5 | 0 | 1.66 | 0.00 | 1.66 | 0.68 | +nan | 0 |
| 20261225/08 | 5 | 0 | 0.62 | 0.00 | 0.62 | 0.22 | +nan | 0 |
| 20261225/08 | 5 | 0 | 0.55 | 0.00 | 0.55 | 0.28 | +nan | 0 |
| 20261225/09 | 5 | 0 | 1.94 | 0.00 | 1.94 | 0.87 | +nan | 0 |
| 20261225/10 | 5 | 0 | 1.16 | 0.00 | 1.16 | 0.56 | +nan | 0 |
| 20261225/11 | 5 | 1 | 0.96 | 0.11 | 1.07 | 0.78 | +0.00 | 2 |
| 20261225/12 | 5 | 0 | 1.44 | 0.05 | 1.49 | 0.81 | +nan | 2 |
| 20261225/13 | 5 | 0 | 1.41 | 0.02 | 1.43 | 0.59 | +nan | 2 |
| 20261225/17 | 4 | 0 | 0.59 | 0.02 | 0.62 | 0.19 | +nan | 2 |
| 20261225/18 | 4 | 0 | 1.69 | -0.02 | 1.66 | 0.58 | +nan | 2 |
| 20261225/19 | 4 | 0 | 0.43 | 0.00 | 0.43 | 0.13 | +nan | 2 |
| 20261225/20 | 5 | 0 | 2.42 | 0.00 | 2.42 | 0.64 | +nan | 2 |
| 20261225/21 | 5 | 0 | 3.67 | 0.02 | 3.69 | 2.66 | +nan | 2 |
| 20261225/22 | 5 | 0 | 2.14 | 0.00 | 2.14 | 1.49 | +nan | 2 |
| 20261225/22 | 4 | 0 | 0.10 | 0.00 | 0.10 | 0.05 | +nan | 2 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.27 | -8.40 | -5.13 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.21 | -7.85 | -4.64 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.90 | -5.62 | -3.71 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.15 | -4.50 | -3.35 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.75 | 0.89 | 2.64 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.81 | 0.00 | 2.81 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.85 | 0.00 | 2.85 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.51 | 0.00 | 3.51 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.27 | 0.00 | 4.27 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.51 | 0.13 | 5.64 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.29 | 0.00 | 6.29 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 11.29 | 9.37 | 20.66 |