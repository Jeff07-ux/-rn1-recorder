# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 71 (61.2 h of data).
- **Reward:** $99.08 (pessimistic $45.23, optimistic $128.16).
- **Fill PnL** (marked to mid): $-66.78 on 41 fills, $370 traded.
- **Net:** $32.31, pessimistic $-21.55. That is about $13 per day (pessimistic $-8).
- **Hours with a positive net:** 61 of 71.

- **Open inventory now:** $0.00 across 0 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $32.31, pessimistic $-21.55. Inventory at liquidation $0.00 against $0.00 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +6.46% (pessimistic -4.31%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $36.21 (pessimistic $17.56, optimistic $47.11).
- **Fill PnL** (marked to mid): $-14.17 on 7 fills, $111 traded.
- **Net:** $22.05, pessimistic $3.39. That is about $25 per day (pessimistic $4).
- **Hours with a positive net:** 21 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261226/08 | 3 | 0 | 1.58 | 0.00 | 1.58 | 0.55 | +nan | 101 |
| 20261226/09 | 3 | 0 | 0.08 | 0.00 | 0.08 | 0.03 | +nan | 101 |
| 20261226/09 | 3 | 0 | 0.11 | 0.00 | 0.11 | 0.05 | +nan | 101 |
| 20261226/10 | 3 | 0 | 3.42 | -4.06 | -0.64 | -1.96 | +nan | 0 |
| 20261226/11 | 5 | 0 | 1.80 | 0.00 | 1.80 | 0.77 | +nan | 0 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.27 | -8.40 | -5.13 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.21 | -7.85 | -4.64 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.90 | -5.62 | -3.71 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.15 | -4.50 | -3.35 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 4.22 | -6.91 | -2.69 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.88 | 0.00 | 2.88 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 2.16 | 0.89 | 3.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.26 | 0.00 | 3.26 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.51 | 0.00 | 3.51 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.27 | 0.00 | 4.27 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.51 | 0.13 | 5.64 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 8.35 | 0.00 | 8.35 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 11.29 | 9.37 | 20.66 |