# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $1.63 (pessimistic $0.74, optimistic $2.69).
- **Fill PnL** (marked to mid): $0.00 on 0 fills, $0 traded.
- **Net:** $1.63, pessimistic $0.74. That is about $39 per day (pessimistic $18).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $0.00 across 0 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1.63, pessimistic $0.74. Inventory at liquidation $0.00 against $0.00 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.33% (pessimistic +0.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $1.63 (pessimistic $0.74, optimistic $2.69).
- **Fill PnL** (marked to mid): $0.00 on 0 fills, $0 traded.
- **Net:** $1.63, pessimistic $0.74. That is about $39 per day (pessimistic $18).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 0 | 1.63 | 0.00 | 1.63 | 0.74 | +nan | 0 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.29 | 0.00 | 0.29 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.48 | 0.00 | 0.48 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.64 | 0.00 | 0.64 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.16 | 0.00 | 0.16 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.29 | 0.00 | 0.29 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.48 | 0.00 | 0.48 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.64 | 0.00 | 0.64 |