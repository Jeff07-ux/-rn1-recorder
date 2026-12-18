# Paper trading: rewards bot, bankroll $300 (forward test)

Strategy: `paper_rw_1back_jump_small_exitguard`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $60, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $2.54 (pessimistic $0.99, optimistic $4.00).
- **Fill PnL** (marked to mid): $7.19 on 27 fills, $185 traded.
- **Net:** $9.73, pessimistic $8.18. That is about $234 per day (pessimistic $196).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $92.48 across 2 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $300, fixed (profits not reinvested). Net since start = +3.24% (pessimistic +2.73%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $2.54 (pessimistic $0.99, optimistic $4.00).
- **Fill PnL** (marked to mid): $7.19 on 27 fills, $185 traded.
- **Net:** $9.73, pessimistic $8.18. That is about $234 per day (pessimistic $196).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/00 | 12 | 27 | 2.54 | 7.19 | 9.73 | 8.18 | +1.38 | 92 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "The Murder of JonBenét Ramsey: Limited Series" be the top US Netflix show  | 0.02 | 0.00 | 0.02 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 0.10 | 0.00 | 0.10 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 0.11 | 0.00 | 0.11 |
| Howard Lutnick out as Secretary of Commerce by January 31, 2027? | 0.12 | 0.00 | 0.12 |
| Will the Reserve Bank of New Zealand increase the official cash rate by 25 bps a | 0.17 | 0.00 | 0.17 |
| Will Yuji Kuroiwa win the 2027 Kanagawa gubernatorial election? | 0.21 | 0.00 | 0.21 |
| Shipping targeted in Hormuz on December 18, 2026? | 0.25 | 0.00 | 0.25 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 0.11 | 0.00 | 0.11 |
| Howard Lutnick out as Secretary of Commerce by January 31, 2027? | 0.12 | 0.00 | 0.12 |
| Will the Reserve Bank of New Zealand increase the official cash rate by 25 bps a | 0.17 | 0.00 | 0.17 |
| Will Yuji Kuroiwa win the 2027 Kanagawa gubernatorial election? | 0.21 | 0.00 | 0.21 |
| Shipping targeted in Hormuz on December 18, 2026? | 0.25 | 0.00 | 0.25 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 0.58 | -0.05 | 0.53 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 0.60 | 0.00 | 0.60 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 0.36 | 7.24 | 7.60 |