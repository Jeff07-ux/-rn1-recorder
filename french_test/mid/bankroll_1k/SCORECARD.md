# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261217/23.

## Since start
- **Hours replayed:** 152 (131.0 h of data).
- **Reward:** $295.49 (pessimistic $137.64, optimistic $453.76).
- **Fill PnL** (marked to mid): $-424.02 on 113 fills, $1,519 traded.
- **Net:** $-128.53, pessimistic $-286.38. That is about $-24 per day (pessimistic $-52).
- **Hours with a positive net:** 114 of 152.

- **Open inventory now:** $51.71 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-132.10, pessimistic $-289.95. Inventory at liquidation $48.14 against $51.71 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -12.85% (pessimistic -28.64%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $25.73 (pessimistic $12.29, optimistic $37.65).
- **Fill PnL** (marked to mid): $-81.21 on 14 fills, $217 traded.
- **Net:** $-55.48, pessimistic $-68.93. That is about $-67 per day (pessimistic $-83).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/20 | 7 | 2 | 2.48 | -0.57 | 1.91 | 0.55 | -1.50 | 15 |
| 20261221/23 | 4 | 2 | 0.41 | -12.59 | -12.18 | -12.41 | -8.50 | 32 |
| 20261222/00 | 6 | 0 | 1.59 | -0.80 | 0.79 | -0.11 | +nan | 31 |
| 20261222/01 | 8 | 1 | 1.86 | 0.90 | 2.76 | 1.74 | +0.00 | 29 |
| 20261222/02 | 7 | 2 | 2.84 | -0.25 | 2.59 | 1.17 | -0.00 | 57 |
| 20261222/03 | 4 | 0 | 1.21 | 0.50 | 1.71 | 1.11 | +nan | 58 |
| 20261222/04 | 6 | 0 | 1.48 | 0.25 | 1.73 | 0.99 | +nan | 58 |
| 20261222/04 | 5 | 0 | 0.53 | 0.00 | 0.53 | 0.26 | +nan | 58 |
| 20261222/05 | 5 | 0 | 2.59 | -2.31 | 0.28 | -0.92 | +nan | 29 |
| 20261222/06 | 9 | 0 | 4.08 | -1.50 | 2.58 | 0.16 | +nan | 28 |
| 20261222/07 | 9 | 0 | 2.42 | -0.25 | 2.17 | 0.70 | +nan | 28 |
| 20261222/08 | 8 | 0 | 1.55 | 0.00 | 1.55 | 0.66 | +nan | 28 |
| 20261222/09 | 2 | 0 | 0.27 | 0.00 | 0.27 | 0.11 | +nan | 28 |
| 20261222/10 | 4 | 0 | 0.13 | 0.00 | 0.13 | 0.06 | +nan | 28 |
| 20261222/10 | 6 | 0 | 0.72 | 0.00 | 0.72 | 0.31 | +nan | 28 |
| 20261222/11 | 6 | 1 | 1.91 | -13.75 | -11.84 | -12.96 | -13.00 | 41 |
| 20261222/12 | 3 | 0 | 0.96 | -0.50 | 0.46 | -0.01 | +nan | 40 |
| 20261222/13 | 2 | 0 | 0.11 | 0.00 | 0.11 | 0.06 | +nan | 40 |
| 20261222/14 | 5 | 0 | 1.23 | 0.25 | 1.48 | 0.85 | +nan | 40 |
| 20261222/15 | 7 | 1 | 0.89 | -9.50 | -8.61 | -9.11 | -8.50 | 74 |
| 20261222/15 | 6 | 1 | 0.76 | -2.78 | -2.02 | -2.40 | -0.50 | 73 |
| 20261222/16 | 6 | 0 | 2.12 | 0.15 | 2.28 | 1.13 | +nan | 63 |
| 20261222/17 | 4 | 0 | 1.01 | 0.00 | 1.01 | 0.46 | +nan | 63 |
| 20261222/18 | 6 | 0 | 0.89 | 0.00 | 0.89 | 0.43 | +nan | 63 |
| 20261222/19 | 7 | 0 | 1.64 | 0.00 | 1.64 | 0.78 | +nan | 63 |
| 20261222/20 | 5 | 0 | 1.30 | 0.00 | 1.30 | 0.61 | +nan | 63 |
| 20261222/20 | 4 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 63 |
| 20261222/21 | 3 | 0 | 1.87 | 0.00 | 1.87 | 1.06 | +nan | 63 |
| 20261222/22 | 6 | 0 | 2.89 | -5.31 | -2.42 | -3.92 | +nan | 28 |
| 20261222/23 | 5 | 0 | 0.47 | 0.00 | 0.47 | 0.20 | +nan | 28 |
| 20261223/00 | 4 | 0 | 0.56 | 0.00 | 0.56 | 0.22 | +nan | 28 |
| 20261223/01 | 2 | 0 | 0.54 | 0.00 | 0.54 | 0.07 | +nan | 28 |
| 20261223/02 | 3 | 0 | 0.17 | 0.00 | 0.17 | 0.07 | +nan | 28 |
| 20261223/03 | 2 | 0 | 0.37 | 0.00 | 0.37 | 0.20 | +nan | 28 |
| 20261223/04 | 3 | 0 | 0.59 | 0.00 | 0.59 | 0.25 | +nan | 28 |
| 20261223/05 | 4 | 0 | 0.79 | 0.00 | 0.79 | 0.32 | +nan | 28 |
| 20261223/06 | 7 | 0 | 1.26 | 0.00 | 1.26 | 0.61 | +nan | 28 |
| 20261223/07 | 10 | 5 | 3.15 | -19.70 | -16.55 | -18.15 | -13.77 | 52 |
| 20261223/08 | 6 | 0 | 1.84 | 0.00 | 1.84 | 0.91 | +nan | 52 |
| 20261223/09 | 2 | 0 | 0.04 | 0.00 | 0.04 | 0.01 | +nan | 52 |
| 20261223/09 | 2 | 0 | 0.16 | 0.00 | 0.16 | 0.06 | +nan | 52 |
| 20261223/10 | 5 | 0 | 1.70 | -3.70 | -2.00 | -2.83 | +nan | 28 |
| 20261223/11 | 9 | 4 | 3.27 | -8.81 | -5.54 | -7.25 | -2.40 | 54 |
| 20261223/12 | 3 | 5 | 0.86 | -18.88 | -18.02 | -18.42 | -9.00 | 174 |
| 20261223/13 | 3 | 0 | 0.25 | 0.00 | 0.25 | 0.10 | +nan | 174 |
| 20261223/14 | 4 | 0 | 0.40 | -24.82 | -24.42 | -24.63 | +nan | 52 |
| 20261223/14 | 4 | 0 | 0.19 | 0.00 | 0.19 | 0.10 | +nan | 52 |
| 20261223/15 | 5 | 0 | 1.41 | 0.00 | 1.41 | 0.69 | +nan | 52 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 10.13 | -34.70 | -24.56 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.70 | -22.50 | -19.80 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 9.64 | -22.75 | -13.11 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.49 | -14.82 | -12.34 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 8.53 | -20.50 | -11.97 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.35 | -17.00 | -10.65 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.72 | -11.51 | -9.79 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 4.72 | -14.39 | -9.66 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 5.59 | 0.00 | 5.59 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.20 | 0.00 | 6.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 6.79 | 0.00 | 6.79 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 9.45 | 0.00 | 9.45 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 8.67 | 1.40 | 10.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 12.18 | 0.00 | 12.18 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 12.28 | 0.00 | 12.28 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 12.76 | 0.00 | 12.76 |