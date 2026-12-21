# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $21.63 (pessimistic $11.37, optimistic $28.75).
- **Fill PnL** (marked to mid): $39.28 on 52 fills, $1,133 traded.
- **Net:** $60.91, pessimistic $50.65. That is about $287 per day (pessimistic $239).
- **Hours with a positive net:** 3 of 6.

- **Open inventory now:** $212.42 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $57.67, pessimistic $47.41. Inventory at liquidation $209.18 against $212.42 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +12.18% (pessimistic +10.13%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $21.63 (pessimistic $11.37, optimistic $28.75).
- **Fill PnL** (marked to mid): $39.28 on 52 fills, $1,133 traded.
- **Net:** $60.91, pessimistic $50.65. That is about $287 per day (pessimistic $239).
- **Hours with a positive net:** 3 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 6 | 4.73 | 0.97 | 5.70 | 3.22 | +0.50 | 107 |
| 20261220/22 | 4 | 6 | 3.96 | -14.00 | -10.05 | -11.98 | +1.08 | 109 |
| 20261220/23 | 3 | 1 | 1.03 | -4.01 | -2.97 | -3.49 | -1.50 | 107 |
| 20261220/23 | 4 | 5 | 5.65 | -12.42 | -6.78 | -8.61 | -6.21 | 196 |
| 20261221/00 | 4 | 12 | 3.47 | 64.19 | 67.66 | 65.64 | -0.34 | 124 |
| 20261221/01 | 4 | 22 | 2.80 | 4.54 | 7.34 | 5.86 | +0.39 | 212 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.90 | -5.04 | -0.14 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.47 | 0.00 | 2.47 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 1.86 | 3.07 | 4.93 |
| Will Spider-Man die in Avengers: Doomsday? | 9.63 | 41.25 | 50.88 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.90 | -5.04 | -0.14 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.47 | 0.00 | 2.47 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 1.86 | 3.07 | 4.93 |
| Will Spider-Man die in Avengers: Doomsday? | 9.63 | 41.25 | 50.88 |