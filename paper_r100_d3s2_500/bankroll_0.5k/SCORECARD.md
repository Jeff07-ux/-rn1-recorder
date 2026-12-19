# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $1.06 (pessimistic $0.44, optimistic $1.79).
- **Fill PnL** (marked to mid): $-3.59 on 3 fills, $89 traded.
- **Net:** $-2.53, pessimistic $-3.15. That is about $-61 per day (pessimistic $-76).
- **Hours with a positive net:** 0 of 1.

- **Open inventory now:** $24.58 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-3.37, pessimistic $-3.99. Inventory at liquidation $23.74 against $24.58 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.51% (pessimistic -0.63%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $1.06 (pessimistic $0.44, optimistic $1.79).
- **Fill PnL** (marked to mid): $-3.59 on 3 fills, $89 traded.
- **Net:** $-2.53, pessimistic $-3.15. That is about $-61 per day (pessimistic $-76).
- **Hours with a positive net:** 0 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/19 | 5 | 3 | 1.06 | -3.59 | -2.53 | -3.15 | -1.30 | 25 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Teyonah Parris as Monica Rambeau? | 0.55 | -3.59 | -3.04 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.14 | 0.00 | 0.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.37 | 0.00 | 0.37 |
| Teyonah Parris as Monica Rambeau? | 0.55 | -3.59 | -3.04 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.14 | 0.00 | 0.14 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.37 | 0.00 | 0.37 |