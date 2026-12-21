# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $5.94 (pessimistic $2.33, optimistic $7.35).
- **Fill PnL** (marked to mid): $-1.07 on 6 fills, $118 traded.
- **Net:** $4.87, pessimistic $1.26. That is about $38 per day (pessimistic $10).
- **Hours with a positive net:** 3 of 4.

- **Open inventory now:** $117.34 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $3.40, pessimistic $-0.21. Inventory at liquidation $115.87 against $117.34 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.97% (pessimistic +0.25%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $5.94 (pessimistic $2.33, optimistic $7.35).
- **Fill PnL** (marked to mid): $-1.07 on 6 fills, $118 traded.
- **Net:** $4.87, pessimistic $1.26. That is about $38 per day (pessimistic $10).
- **Hours with a positive net:** 3 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 0 | 3.61 | 0.00 | 3.61 | 1.38 | +nan | 0 |
| 20261220/22 | 5 | 0 | 1.10 | 0.00 | 1.10 | 0.48 | +nan | 0 |
| 20261220/23 | 4 | 1 | 0.38 | 0.50 | 0.88 | 0.66 | +2.50 | 12 |
| 20261220/23 | 4 | 5 | 0.85 | -1.57 | -0.73 | -1.26 | -0.50 | 117 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Cuban regime falls by December 31, 2027? | 0.58 | -1.37 | -0.79 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.27 | 0.00 | 0.27 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.30 | 0.00 | 0.30 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.27 | 0.00 | 0.27 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.30 | 0.00 | 0.30 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.32 | 0.00 | 0.32 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.65 | 0.30 | 0.95 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.48 | 0.00 | 1.48 |