# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $4.73 (pessimistic $2.25, optimistic $6.12).
- **Fill PnL** (marked to mid): $0.97 on 6 fills, $106 traded.
- **Net:** $5.70, pessimistic $3.22. That is about $137 per day (pessimistic $77).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $107.13 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $0.83, pessimistic $-1.65. Inventory at liquidation $102.26 against $107.13 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +1.14% (pessimistic +0.64%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $4.73 (pessimistic $2.25, optimistic $6.12).
- **Fill PnL** (marked to mid): $0.97 on 6 fills, $106 traded.
- **Net:** $5.70, pessimistic $3.22. That is about $137 per day (pessimistic $77).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 6 | 4.73 | 0.97 | 5.70 | 3.22 | +0.50 | 107 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.03 | 0.00 | 0.03 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 0.76 | 0.00 | 0.76 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.38 | 0.50 | 0.88 |
| Anthropic announces its own chip before 2028? | 0.91 | 0.00 | 0.91 |
| Will Spider-Man die in Avengers: Doomsday? | 2.65 | 0.47 | 3.13 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.03 | 0.00 | 0.03 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 0.76 | 0.00 | 0.76 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 0.38 | 0.50 | 0.88 |
| Anthropic announces its own chip before 2028? | 0.91 | 0.00 | 0.91 |
| Will Spider-Man die in Avengers: Doomsday? | 2.65 | 0.47 | 3.13 |