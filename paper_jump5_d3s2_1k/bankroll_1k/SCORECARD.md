# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $1.42 (pessimistic $0.57, optimistic $2.05).
- **Fill PnL** (marked to mid): $-19.59 on 4 fills, $139 traded.
- **Net:** $-18.17, pessimistic $-19.02. That is about $-436 per day (pessimistic $-456).
- **Hours with a positive net:** 0 of 1.

- **Open inventory now:** $58.58 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-36.57, pessimistic $-37.42. Inventory at liquidation $40.18 against $58.58 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -1.82% (pessimistic -1.90%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $1.42 (pessimistic $0.57, optimistic $2.05).
- **Fill PnL** (marked to mid): $-19.59 on 4 fills, $139 traded.
- **Net:** $-18.17, pessimistic $-19.02. That is about $-436 per day (pessimistic $-456).
- **Hours with a positive net:** 0 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/19 | 10 | 4 | 1.42 | -19.59 | -18.17 | -19.02 | -8.09 | 59 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.20 | -16.00 | -15.80 |
| Teyonah Parris as Monica Rambeau? | 0.58 | -3.59 | -3.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.64 | 0.00 | 0.64 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.20 | -16.00 | -15.80 |
| Teyonah Parris as Monica Rambeau? | 0.58 | -3.59 | -3.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.64 | 0.00 | 0.64 |