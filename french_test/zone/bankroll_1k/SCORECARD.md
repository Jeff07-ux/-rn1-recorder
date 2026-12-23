# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/23.

## Since start
- **Hours replayed:** 151 (130.0 h of data).
- **Reward:** $365.75 (pessimistic $155.77, optimistic $522.32).
- **Fill PnL** (marked to mid): $-79.85 on 31 fills, $481 traded.
- **Net:** $285.90, pessimistic $75.92. That is about $53 per day (pessimistic $14).
- **Hours with a positive net:** 143 of 151.

- **Open inventory now:** $38.64 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $285.20, pessimistic $75.22. Inventory at liquidation $37.94 against $38.64 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +28.59% (pessimistic +7.59%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $41.34 (pessimistic $17.50, optimistic $59.08).
- **Fill PnL** (marked to mid): $-22.81 on 8 fills, $163 traded.
- **Net:** $18.53, pessimistic $-5.31. That is about $22 per day (pessimistic $-6).
- **Hours with a positive net:** 22 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/20 | 9 | 0 | 4.18 | -0.03 | 4.15 | 1.93 | +nan | 5 |
| 20261221/23 | 9 | 0 | 0.56 | 0.00 | 0.56 | 0.26 | +nan | 5 |
| 20261222/00 | 10 | 0 | 1.29 | -0.06 | 1.23 | 0.55 | +nan | 5 |
| 20261222/01 | 9 | 0 | 2.73 | 0.00 | 2.73 | 1.31 | +nan | 5 |
| 20261222/02 | 9 | 0 | 3.18 | 0.00 | 3.18 | 1.56 | +nan | 5 |
| 20261222/03 | 6 | 0 | 1.66 | 0.00 | 1.66 | 0.81 | +nan | 5 |
| 20261222/04 | 9 | 0 | 2.16 | 0.06 | 2.22 | 0.67 | +nan | 5 |
| 20261222/04 | 9 | 0 | 0.36 | 0.00 | 0.36 | 0.14 | +nan | 5 |
| 20261222/05 | 9 | 0 | 0.86 | 0.00 | 0.86 | 0.35 | +nan | 5 |
| 20261222/06 | 9 | 0 | 2.95 | 0.00 | 2.95 | 1.28 | +nan | 5 |
| 20261222/07 | 10 | 0 | 4.92 | 0.00 | 4.92 | 1.96 | +nan | 5 |
| 20261222/08 | 10 | 0 | 3.48 | 0.00 | 3.48 | 1.28 | +nan | 5 |
| 20261222/09 | 10 | 0 | 3.00 | -0.06 | 2.93 | 1.23 | +nan | 5 |
| 20261222/10 | 9 | 0 | 0.19 | 0.00 | 0.19 | 0.08 | +nan | 5 |
| 20261222/10 | 9 | 0 | 1.64 | 0.00 | 1.64 | 0.79 | +nan | 5 |
| 20261222/11 | 10 | 0 | 1.68 | -0.06 | 1.62 | 0.67 | +nan | 5 |
| 20261222/12 | 9 | 0 | 2.63 | 0.00 | 2.63 | 1.25 | +nan | 5 |
| 20261222/13 | 6 | 0 | 2.62 | 0.06 | 2.68 | 1.48 | +nan | 5 |
| 20261222/14 | 9 | 0 | 1.54 | 0.03 | 1.57 | 0.71 | +nan | 5 |
| 20261222/15 | 9 | 2 | 0.70 | -4.50 | -3.80 | -4.18 | -0.50 | 89 |
| 20261222/15 | 10 | 2 | 0.79 | 2.88 | 3.66 | 3.21 | +4.00 | 61 |
| 20261222/16 | 10 | 5 | 3.44 | -0.43 | 3.01 | 1.11 | -1.83 | 68 |
| 20261222/17 | 9 | 0 | 4.96 | 0.00 | 4.96 | 2.39 | +nan | 68 |
| 20261222/18 | 10 | 0 | 1.37 | 0.06 | 1.43 | 0.62 | +nan | 68 |
| 20261222/19 | 9 | 0 | 1.45 | -0.13 | 1.32 | 0.60 | +nan | 68 |
| 20261222/20 | 10 | 0 | 5.07 | 0.25 | 5.33 | 2.68 | +nan | 69 |
| 20261222/20 | 3 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 69 |
| 20261222/21 | 4 | 0 | 0.60 | -0.19 | 0.41 | 0.08 | +nan | 68 |
| 20261222/22 | 9 | 2 | 1.48 | -11.69 | -10.20 | -11.04 | -8.33 | 14 |
| 20261222/23 | 9 | 0 | 1.03 | 0.00 | 1.03 | 0.42 | +nan | 14 |
| 20261223/00 | 9 | 0 | 1.97 | 0.00 | 1.97 | 0.88 | +nan | 14 |
| 20261223/01 | 9 | 0 | 1.60 | 0.00 | 1.60 | 0.69 | +nan | 14 |
| 20261223/02 | 7 | 0 | 0.30 | 0.03 | 0.33 | 0.16 | +nan | 14 |
| 20261223/03 | 2 | 0 | 0.10 | 0.00 | 0.10 | 0.05 | +nan | 14 |
| 20261223/04 | 10 | 0 | 2.69 | -0.63 | 2.06 | 0.52 | +nan | 5 |
| 20261223/05 | 9 | 0 | 2.54 | 0.13 | 2.66 | 0.81 | +nan | 5 |
| 20261223/06 | 10 | 0 | 2.01 | 0.00 | 2.01 | 0.79 | +nan | 5 |
| 20261223/07 | 9 | 0 | 1.12 | 0.00 | 1.12 | 0.42 | +nan | 5 |
| 20261223/08 | 9 | 0 | 1.33 | 0.00 | 1.33 | 0.55 | +nan | 5 |
| 20261223/09 | 6 | 0 | 0.16 | -0.09 | 0.07 | -0.04 | +nan | 5 |
| 20261223/09 | 7 | 0 | 1.31 | -0.03 | 1.28 | 0.52 | +nan | 5 |
| 20261223/10 | 9 | 0 | 3.55 | 0.38 | 3.93 | 2.19 | +nan | 6 |
| 20261223/11 | 9 | 5 | 3.98 | -9.28 | -5.30 | -7.93 | -3.00 | 5 |
| 20261223/12 | 9 | 1 | 2.34 | -1.56 | 0.78 | -0.54 | -2.50 | 39 |
| 20261223/13 | 9 | 0 | 2.97 | 0.00 | 2.97 | 1.48 | +nan | 39 |
| 20261223/14 | 9 | 0 | 1.15 | 0.00 | 1.15 | 0.50 | +nan | 39 |
| 20261223/14 | 9 | 0 | 0.42 | 0.00 | 0.42 | 0.19 | +nan | 39 |
| 20261223/15 | 9 | 0 | 2.16 | 0.00 | 2.16 | 0.73 | +nan | 39 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.82 | -11.29 | -8.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.22 | -10.50 | -8.28 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.50 | -9.50 | -8.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.78 | -4.50 | -2.72 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.69 | -1.50 | -0.81 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 9.63 | -10.00 | -0.37 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.01 | 0.00 | 0.01 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.41 | 0.00 | 7.41 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.72 | 0.00 | 7.72 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 7.83 | 0.00 | 7.83 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 9.04 | 0.00 | 9.04 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 9.09 | 0.00 | 9.09 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 9.12 | 0.00 | 9.12 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 19.71 | -10.24 | 9.47 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 20.65 | 0.00 | 20.65 |