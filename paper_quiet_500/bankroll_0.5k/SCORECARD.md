# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $11.30 (pessimistic $3.73, optimistic $11.64).
- **Fill PnL** (marked to mid): $-7.93 on 10 fills, $187 traded.
- **Net:** $3.37, pessimistic $-4.21. That is about $16 per day (pessimistic $-20).
- **Hours with a positive net:** 4 of 6.

- **Open inventory now:** $138.88 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-4.60, pessimistic $-12.18. Inventory at liquidation $130.91 against $138.88 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.67% (pessimistic -0.84%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $11.30 (pessimistic $3.73, optimistic $11.64).
- **Fill PnL** (marked to mid): $-7.93 on 10 fills, $187 traded.
- **Net:** $3.37, pessimistic $-4.21. That is about $16 per day (pessimistic $-20).
- **Hours with a positive net:** 4 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 0 | 3.61 | 0.00 | 3.61 | 1.38 | +nan | 0 |
| 20261220/22 | 5 | 0 | 1.10 | 0.00 | 1.10 | 0.48 | +nan | 0 |
| 20261220/23 | 4 | 1 | 0.38 | 0.50 | 0.88 | 0.66 | +2.50 | 12 |
| 20261220/23 | 4 | 5 | 0.85 | -1.57 | -0.73 | -1.26 | -0.50 | 117 |
| 20261221/00 | 5 | 2 | 3.08 | -12.60 | -9.52 | -11.84 | -10.15 | 144 |
| 20261221/01 | 5 | 2 | 2.28 | 5.74 | 8.02 | 6.37 | -2.50 | 139 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.71 | -6.96 | -6.24 |
| Cuban regime falls by December 31, 2027? | 0.93 | -1.37 | -0.44 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.27 | 0.00 | 0.27 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.30 | 0.00 | 0.30 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.32 | 0.00 | 0.32 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.98 | 0.40 | 1.38 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.99 | 0.00 | 1.99 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 2.50 | 0.00 | 2.50 |