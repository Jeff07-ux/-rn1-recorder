# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $9.02 (pessimistic $3.09, optimistic $9.79).
- **Fill PnL** (marked to mid): $-13.67 on 8 fills, $158 traded.
- **Net:** $-4.65, pessimistic $-10.58. That is about $-27 per day (pessimistic $-62).
- **Hours with a positive net:** 3 of 5.

- **Open inventory now:** $143.95 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-9.69, pessimistic $-15.62. Inventory at liquidation $138.91 against $143.95 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.93% (pessimistic -2.12%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $9.02 (pessimistic $3.09, optimistic $9.79).
- **Fill PnL** (marked to mid): $-13.67 on 8 fills, $158 traded.
- **Net:** $-4.65, pessimistic $-10.58. That is about $-27 per day (pessimistic $-62).
- **Hours with a positive net:** 3 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 0 | 3.61 | 0.00 | 3.61 | 1.38 | +nan | 0 |
| 20261220/22 | 5 | 0 | 1.10 | 0.00 | 1.10 | 0.48 | +nan | 0 |
| 20261220/23 | 4 | 1 | 0.38 | 0.50 | 0.88 | 0.66 | +2.50 | 12 |
| 20261220/23 | 4 | 5 | 0.85 | -1.57 | -0.73 | -1.26 | -0.50 | 117 |
| 20261221/00 | 5 | 2 | 3.08 | -12.60 | -9.52 | -11.84 | -10.15 | 144 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.57 | -12.70 | -12.13 |
| Cuban regime falls by December 31, 2027? | 0.80 | -1.37 | -0.57 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.27 | 0.00 | 0.27 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.27 | 0.00 | 0.27 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.30 | 0.00 | 0.30 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.32 | 0.00 | 0.32 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.09 | 0.00 | 1.09 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.83 | 0.40 | 1.23 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 2.50 | 0.00 | 2.50 |