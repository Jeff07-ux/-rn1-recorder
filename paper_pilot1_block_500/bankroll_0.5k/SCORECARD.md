# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $8.68 (pessimistic $4.27, optimistic $11.50).
- **Fill PnL** (marked to mid): $-13.03 on 12 fills, $222 traded.
- **Net:** $-4.34, pessimistic $-8.76. That is about $-52 per day (pessimistic $-105).
- **Hours with a positive net:** 1 of 2.

- **Open inventory now:** $109.36 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-9.76, pessimistic $-14.18. Inventory at liquidation $103.94 against $109.36 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.87% (pessimistic -1.75%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $8.68 (pessimistic $4.27, optimistic $11.50).
- **Fill PnL** (marked to mid): $-13.03 on 12 fills, $222 traded.
- **Net:** $-4.34, pessimistic $-8.76. That is about $-52 per day (pessimistic $-105).
- **Hours with a positive net:** 1 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 6 | 4.73 | 0.97 | 5.70 | 3.22 | +0.50 | 107 |
| 20261220/22 | 4 | 6 | 3.96 | -14.00 | -10.05 | -11.98 | +1.08 | 109 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 4.54 | -12.52 | -7.98 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.03 | 0.00 | 0.03 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 1.15 | -0.51 | 0.63 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.37 | 0.00 | 1.37 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |
| Will Spider-Man die in Avengers: Doomsday? | 4.54 | -12.52 | -7.98 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.03 | 0.00 | 0.03 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 1.15 | -0.51 | 0.63 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.37 | 0.00 | 1.37 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |