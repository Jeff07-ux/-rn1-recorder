# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $2.05 (pessimistic $0.79, optimistic $2.79).
- **Fill PnL** (marked to mid): $-16.96 on 8 fills, $185 traded.
- **Net:** $-14.91, pessimistic $-16.17. That is about $-358 per day (pessimistic $-388).
- **Hours with a positive net:** 0 of 1.

- **Open inventory now:** $168.24 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-18.41, pessimistic $-19.67. Inventory at liquidation $164.74 against $168.24 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -2.98% (pessimistic -3.23%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $2.05 (pessimistic $0.79, optimistic $2.79).
- **Fill PnL** (marked to mid): $-16.96 on 8 fills, $185 traded.
- **Net:** $-14.91, pessimistic $-16.17. That is about $-358 per day (pessimistic $-388).
- **Hours with a positive net:** 0 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/13 | 4 | 8 | 2.05 | -16.96 | -14.91 | -16.17 | -3.95 | 168 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.57 | -11.92 | -11.35 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 1.08 | -5.03 | -3.95 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.17 | 0.00 | 0.17 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.23 | 0.00 | 0.23 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.57 | -11.92 | -11.35 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 1.08 | -5.03 | -3.95 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.17 | 0.00 | 0.17 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.23 | 0.00 | 0.23 |