# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $3.61 (pessimistic $1.38, optimistic $3.53).
- **Fill PnL** (marked to mid): $0.00 on 0 fills, $0 traded.
- **Net:** $3.61, pessimistic $1.38. That is about $86 per day (pessimistic $33).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $0.00 across 0 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $3.61, pessimistic $1.38. Inventory at liquidation $0.00 against $0.00 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.72% (pessimistic +0.28%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $3.61 (pessimistic $1.38, optimistic $3.53).
- **Fill PnL** (marked to mid): $0.00 on 0 fills, $0 traded.
- **Net:** $3.61, pessimistic $1.38. That is about $86 per day (pessimistic $33).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 0 | 3.61 | 0.00 | 3.61 | 1.38 | +nan | 0 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.27 | 0.00 | 0.27 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.30 | 0.00 | 0.30 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.45 | 0.00 | 1.45 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.27 | 0.00 | 0.27 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.30 | 0.00 | 0.30 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.43 | 0.00 | 1.43 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.45 | 0.00 | 1.45 |