# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $14.25 (pessimistic $4.94, optimistic $15.96).
- **Fill PnL** (marked to mid): $-3.44 on 11 fills, $260 traded.
- **Net:** $10.81, pessimistic $1.50. That is about $37 per day (pessimistic $5).
- **Hours with a positive net:** 6 of 8.

- **Open inventory now:** $94.56 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $7.59, pessimistic $-1.72. Inventory at liquidation $91.34 against $94.56 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.16% (pessimistic +0.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $14.25 (pessimistic $4.94, optimistic $15.96).
- **Fill PnL** (marked to mid): $-3.44 on 11 fills, $260 traded.
- **Net:** $10.81, pessimistic $1.50. That is about $37 per day (pessimistic $5).
- **Hours with a positive net:** 6 of 8.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 0 | 3.61 | 0.00 | 3.61 | 1.38 | +nan | 0 |
| 20261220/22 | 5 | 0 | 1.10 | 0.00 | 1.10 | 0.48 | +nan | 0 |
| 20261220/23 | 4 | 1 | 0.38 | 0.50 | 0.88 | 0.66 | +2.50 | 12 |
| 20261220/23 | 4 | 5 | 0.85 | -1.57 | -0.73 | -1.26 | -0.50 | 117 |
| 20261221/00 | 5 | 2 | 3.08 | -12.60 | -9.52 | -11.84 | -10.15 | 144 |
| 20261221/01 | 5 | 2 | 2.28 | 5.74 | 8.02 | 6.37 | -2.50 | 139 |
| 20261221/02 | 6 | 0 | 1.52 | 0.00 | 1.52 | 0.59 | +nan | 139 |
| 20261221/03 | 5 | 1 | 1.43 | 4.49 | 5.92 | 5.11 | +0.50 | 95 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.99 | -5.83 | -4.84 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.21 | 0.00 | 0.21 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.52 | 0.00 | 0.52 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.65 | 0.00 | 0.65 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.11 | 0.40 | 1.51 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Cuban regime falls by December 31, 2027? | 1.33 | 1.98 | 3.32 |