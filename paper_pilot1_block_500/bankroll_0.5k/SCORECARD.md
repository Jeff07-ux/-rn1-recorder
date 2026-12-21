# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $18.83 (pessimistic $10.06, optimistic $24.14).
- **Fill PnL** (marked to mid): $34.73 on 30 fills, $619 traded.
- **Net:** $53.56, pessimistic $44.79. That is about $315 per day (pessimistic $263).
- **Hours with a positive net:** 2 of 5.

- **Open inventory now:** $123.88 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $47.93, pessimistic $39.16. Inventory at liquidation $118.25 against $123.88 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +10.71% (pessimistic +8.96%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $18.83 (pessimistic $10.06, optimistic $24.14).
- **Fill PnL** (marked to mid): $34.73 on 30 fills, $619 traded.
- **Net:** $53.56, pessimistic $44.79. That is about $315 per day (pessimistic $263).
- **Hours with a positive net:** 2 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/21 | 5 | 6 | 4.73 | 0.97 | 5.70 | 3.22 | +0.50 | 107 |
| 20261220/22 | 4 | 6 | 3.96 | -14.00 | -10.05 | -11.98 | +1.08 | 109 |
| 20261220/23 | 3 | 1 | 1.03 | -4.01 | -2.97 | -3.49 | -1.50 | 107 |
| 20261220/23 | 4 | 5 | 5.65 | -12.42 | -6.78 | -8.61 | -6.21 | 196 |
| 20261221/00 | 4 | 12 | 3.47 | 64.19 | 67.66 | 65.64 | -0.34 | 124 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.82 | -5.60 | -1.78 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.47 | 0.00 | 2.47 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 1.49 | 2.56 | 4.05 |
| Will Spider-Man die in Avengers: Doomsday? | 9.10 | 37.78 | 46.88 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.82 | -5.60 | -1.78 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Anthropic announces its own chip before 2028? | 1.60 | 0.00 | 1.60 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.47 | 0.00 | 2.47 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 1.49 | 2.56 | 4.05 |
| Will Spider-Man die in Avengers: Doomsday? | 9.10 | 37.78 | 46.88 |