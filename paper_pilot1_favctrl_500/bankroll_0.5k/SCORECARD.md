# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $4.52 (pessimistic $2.07, optimistic $6.24).
- **Fill PnL** (marked to mid): $8.41 on 12 fills, $294 traded.
- **Net:** $12.93, pessimistic $10.48. That is about $310 per day (pessimistic $251).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $102.25 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $3.76, pessimistic $1.31. Inventory at liquidation $93.08 against $102.25 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.59% (pessimistic +2.10%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $4.52 (pessimistic $2.07, optimistic $6.24).
- **Fill PnL** (marked to mid): $8.41 on 12 fills, $294 traded.
- **Net:** $12.93, pessimistic $10.48. That is about $310 per day (pessimistic $251).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 5 | 12 | 4.52 | 8.41 | 12.93 | 10.48 | -0.34 | 102 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.47 | -3.00 | -1.53 |
| Will 2 Fed rate hikes happen in 2027? | 0.07 | 0.00 | 0.07 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.21 | 0.00 | 1.21 |
| Will Spider-Man die in Avengers: Doomsday? | 1.32 | 11.41 | 12.73 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.47 | -3.00 | -1.53 |
| Will 2 Fed rate hikes happen in 2027? | 0.07 | 0.00 | 0.07 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.21 | 0.00 | 1.21 |
| Will Spider-Man die in Avengers: Doomsday? | 1.32 | 11.41 | 12.73 |