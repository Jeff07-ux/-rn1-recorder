# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $15.36 (pessimistic $8.60, optimistic $19.90).
- **Fill PnL** (marked to mid): $-29.46 on 18 fills, $326 traded.
- **Net:** $-14.10, pessimistic $-20.85. That is about $-110 per day (pessimistic $-162).
- **Hours with a positive net:** 1 of 4.

- **Open inventory now:** $196.13 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-34.39, pessimistic $-41.14. Inventory at liquidation $175.84 against $196.13 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -2.82% (pessimistic -4.17%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $15.36 (pessimistic $8.60, optimistic $19.90).
- **Fill PnL** (marked to mid): $-29.46 on 18 fills, $326 traded.
- **Net:** $-14.10, pessimistic $-20.85. That is about $-110 per day (pessimistic $-162).
- **Hours with a positive net:** 1 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 6 | 4.73 | 0.97 | 5.70 | 3.22 | +0.50 | 107 |
| 20261220/22 | 4 | 6 | 3.96 | -14.00 | -10.05 | -11.98 | +1.08 | 109 |
| 20261220/23 | 3 | 1 | 1.03 | -4.01 | -2.97 | -3.49 | -1.50 | 107 |
| 20261220/23 | 4 | 5 | 5.65 | -12.42 | -6.78 | -8.61 | -6.21 | 196 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 7.89 | -18.35 | -10.46 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.35 | -10.60 | -8.25 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 1.15 | -0.51 | 0.63 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.03 | 0.00 | 2.03 |
| Will Spider-Man die in Avengers: Doomsday? | 7.89 | -18.35 | -10.46 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.35 | -10.60 | -8.25 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 1.15 | -0.51 | 0.63 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.03 | 0.00 | 2.03 |