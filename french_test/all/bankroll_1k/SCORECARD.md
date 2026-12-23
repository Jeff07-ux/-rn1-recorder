# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/23.

## Since start
- **Hours replayed:** 153 (132.0 h of data).
- **Reward:** $431.75 (pessimistic $189.56, optimistic $617.33).
- **Fill PnL** (marked to mid): $-316.54 on 86 fills, $1,330 traded.
- **Net:** $115.21, pessimistic $-126.98. That is about $21 per day (pessimistic $-23).
- **Hours with a positive net:** 125 of 153.

- **Open inventory now:** $62.09 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $111.70, pessimistic $-130.49. Inventory at liquidation $58.58 against $62.09 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +11.52% (pessimistic -12.70%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $50.59 (pessimistic $22.55, optimistic $71.52).
- **Fill PnL** (marked to mid): $-103.64 on 22 fills, $380 traded.
- **Net:** $-53.05, pessimistic $-81.09. That is about $-64 per day (pessimistic $-97).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/20 | 10 | 2 | 4.14 | -0.60 | 3.54 | 1.23 | -1.50 | 17 |
| 20261221/23 | 9 | 2 | 0.82 | -12.59 | -11.78 | -12.22 | -8.50 | 34 |
| 20261222/00 | 11 | 0 | 2.31 | -0.06 | 2.25 | 0.98 | +nan | 34 |
| 20261222/01 | 11 | 0 | 2.92 | 0.00 | 2.92 | 1.33 | +nan | 34 |
| 20261222/02 | 9 | 0 | 4.53 | 0.00 | 4.53 | 2.31 | +nan | 34 |
| 20261222/03 | 9 | 0 | 2.65 | 0.00 | 2.65 | 1.31 | +nan | 34 |
| 20261222/04 | 10 | 0 | 3.11 | 0.06 | 3.18 | 1.17 | +nan | 34 |
| 20261222/04 | 9 | 0 | 0.77 | 0.00 | 0.77 | 0.36 | +nan | 34 |
| 20261222/05 | 9 | 0 | 2.49 | -2.56 | -0.07 | -1.25 | +nan | 5 |
| 20261222/06 | 10 | 0 | 4.74 | 0.00 | 4.74 | 2.05 | +nan | 5 |
| 20261222/07 | 10 | 0 | 4.57 | 0.00 | 4.57 | 1.69 | +nan | 5 |
| 20261222/08 | 10 | 0 | 3.59 | 0.00 | 3.59 | 1.28 | +nan | 5 |
| 20261222/09 | 10 | 0 | 2.67 | -0.06 | 2.61 | 1.10 | +nan | 5 |
| 20261222/10 | 8 | 0 | 0.22 | 0.00 | 0.22 | 0.10 | +nan | 5 |
| 20261222/10 | 9 | 0 | 1.11 | 0.00 | 1.11 | 0.48 | +nan | 5 |
| 20261222/11 | 10 | 1 | 2.56 | -13.56 | -11.00 | -12.47 | -13.00 | 19 |
| 20261222/12 | 10 | 0 | 3.05 | -0.50 | 2.55 | 1.00 | +nan | 18 |
| 20261222/13 | 8 | 0 | 2.73 | 0.06 | 2.79 | 1.54 | +nan | 18 |
| 20261222/14 | 9 | 0 | 1.33 | 0.03 | 1.36 | 0.60 | +nan | 18 |
| 20261222/15 | 10 | 3 | 1.04 | -14.00 | -12.96 | -13.53 | -4.50 | 135 |
| 20261222/15 | 10 | 3 | 1.34 | -0.16 | 1.19 | 0.49 | +3.33 | 106 |
| 20261222/16 | 9 | 0 | 2.87 | 0.63 | 3.50 | 1.80 | +nan | 97 |
| 20261222/17 | 9 | 0 | 3.43 | 0.00 | 3.43 | 1.71 | +nan | 97 |
| 20261222/18 | 10 | 0 | 1.44 | 0.06 | 1.51 | 0.69 | +nan | 97 |
| 20261222/19 | 9 | 0 | 2.31 | -0.13 | 2.18 | 1.07 | +nan | 97 |
| 20261222/20 | 10 | 0 | 4.63 | 0.25 | 4.89 | 2.49 | +nan | 97 |
| 20261222/20 | 7 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 97 |
| 20261222/21 | 7 | 0 | 2.47 | -0.19 | 2.28 | 1.13 | +nan | 97 |
| 20261222/22 | 9 | 2 | 3.42 | -16.61 | -13.19 | -15.01 | -8.33 | 14 |
| 20261222/23 | 9 | 0 | 1.13 | 0.00 | 1.13 | 0.47 | +nan | 14 |
| 20261223/00 | 9 | 0 | 1.70 | 0.00 | 1.70 | 0.76 | +nan | 14 |
| 20261223/01 | 9 | 0 | 1.64 | 0.00 | 1.64 | 0.69 | +nan | 14 |
| 20261223/02 | 10 | 0 | 0.46 | 0.03 | 0.49 | 0.24 | +nan | 14 |
| 20261223/03 | 4 | 0 | 0.47 | 0.00 | 0.47 | 0.25 | +nan | 14 |
| 20261223/04 | 10 | 0 | 2.52 | -0.63 | 1.89 | 0.49 | +nan | 5 |
| 20261223/05 | 9 | 0 | 2.78 | 0.13 | 2.90 | 0.92 | +nan | 5 |
| 20261223/06 | 10 | 0 | 2.24 | 0.00 | 2.24 | 0.98 | +nan | 5 |
| 20261223/07 | 9 | 5 | 2.58 | -19.70 | -17.12 | -18.49 | -13.77 | 30 |
| 20261223/08 | 9 | 0 | 1.53 | 0.00 | 1.53 | 0.67 | +nan | 30 |
| 20261223/09 | 8 | 0 | 0.20 | -0.09 | 0.11 | -0.02 | +nan | 30 |
| 20261223/09 | 9 | 0 | 1.46 | -0.03 | 1.43 | 0.58 | +nan | 30 |
| 20261223/10 | 9 | 0 | 4.05 | -3.32 | 0.73 | -1.24 | +nan | 6 |
| 20261223/11 | 9 | 9 | 4.68 | -18.10 | -13.42 | -16.44 | -2.71 | 31 |
| 20261223/12 | 9 | 6 | 2.92 | -20.43 | -17.51 | -19.07 | -7.92 | 184 |
| 20261223/13 | 8 | 0 | 2.39 | 0.00 | 2.39 | 1.16 | +nan | 184 |
| 20261223/14 | 8 | 0 | 1.02 | -24.82 | -23.80 | -24.35 | +nan | 62 |
| 20261223/14 | 9 | 0 | 0.57 | 0.00 | 0.57 | 0.26 | +nan | 62 |
| 20261223/15 | 10 | 0 | 3.41 | 0.00 | 3.41 | 1.35 | +nan | 62 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 10.41 | -33.70 | -23.29 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.26 | -22.50 | -20.24 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.85 | -22.75 | -14.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 4.13 | -17.00 | -12.87 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 8.45 | -20.50 | -12.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.82 | -11.29 | -9.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 3.38 | -12.55 | -9.17 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.75 | -9.88 | -8.13 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.08 | 0.00 | 7.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.18 | 0.00 | 7.18 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.40 | 0.00 | 7.40 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 8.76 | 0.00 | 8.76 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 9.23 | 0.00 | 9.23 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 8.02 | 1.40 | 9.42 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 20.76 | -10.24 | 10.52 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 19.91 | 0.00 | 19.91 |