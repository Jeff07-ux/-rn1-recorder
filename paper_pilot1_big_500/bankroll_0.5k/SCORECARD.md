# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $4.53 (pessimistic $1.69, optimistic $5.94).
- **Fill PnL** (marked to mid): $-13.93 on 12 fills, $284 traded.
- **Net:** $-9.40, pessimistic $-12.24. That is about $-113 per day (pessimistic $-147).
- **Hours with a positive net:** 1 of 2.

- **Open inventory now:** $169.86 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-12.88, pessimistic $-15.72. Inventory at liquidation $166.38 against $169.86 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -1.88% (pessimistic -2.45%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 2 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $4.53 (pessimistic $1.69, optimistic $5.94).
- **Fill PnL** (marked to mid): $-13.93 on 12 fills, $284 traded.
- **Net:** $-9.40, pessimistic $-12.24. That is about $-113 per day (pessimistic $-147).
- **Hours with a positive net:** 1 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/13 | 4 | 8 | 2.05 | -16.96 | -14.91 | -16.17 | -3.95 | 168 |
| 20261221/14 | 2 | 4 | 2.48 | 3.02 | 5.51 | 3.93 | -2.42 | 170 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 2.49 | -8.05 | -5.56 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.64 | -5.88 | -4.25 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.17 | 0.00 | 0.17 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.23 | 0.00 | 0.23 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 2.49 | -8.05 | -5.56 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.64 | -5.88 | -4.25 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.17 | 0.00 | 0.17 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.23 | 0.00 | 0.23 |