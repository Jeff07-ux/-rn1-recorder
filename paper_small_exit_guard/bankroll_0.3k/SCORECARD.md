# Paper trading: rewards bot, bankroll $300 (forward test)

Strategy: `paper_rw_1back_jump_small_exitguard`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $60, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $11.61 (pessimistic $5.33, optimistic $16.74).
- **Fill PnL** (marked to mid): $9.36 on 102 fills, $841 traded.
- **Net:** $20.96, pessimistic $14.69. That is about $163 per day (pessimistic $114).
- **Hours with a positive net:** 3 of 4.

- **Open inventory now:** $31.70 across 7 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $300, fixed (profits not reinvested). Net since start = +6.99% (pessimistic +4.90%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $275 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $11.61 (pessimistic $5.33, optimistic $16.74).
- **Fill PnL** (marked to mid): $9.36 on 102 fills, $841 traded.
- **Net:** $20.96, pessimistic $14.69. That is about $163 per day (pessimistic $114).
- **Hours with a positive net:** 3 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/00 | 12 | 27 | 2.54 | 7.19 | 9.73 | 8.18 | +1.38 | 92 |
| 20261218/01 | 6 | 7 | 2.38 | 1.15 | 3.54 | 2.17 | -0.33 | 111 |
| 20261218/02 | 9 | 13 | 1.67 | -6.13 | -4.46 | -5.38 | -1.14 | 162 |
| 20261218/02 | 8 | 55 | 5.01 | 7.14 | 12.15 | 9.71 | -0.48 | 32 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "The Murder of JonBenét Ramsey: Limited Series" be the top US Netflix show  | 0.02 | 0.00 | 0.02 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 0.18 | -0.15 | 0.03 |
| Will "Avengers: Doomsday" score at least 39 on the Rotten Tomatoes Tomatometer? | 0.04 | 0.00 | 0.04 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 0.05 | 0.00 | 0.05 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.07 | 0.00 | 0.07 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 0.10 | 0.00 | 0.10 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 0.11 | 0.00 | 0.11 |
| Howard Lutnick out as Secretary of Commerce by January 31, 2027? | 0.12 | 0.00 | 0.12 |
| Shipping targeted in Hormuz on December 18, 2026? | 0.31 | 0.00 | 0.31 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.39 | 0.00 | 0.39 |
| Will Spider-Man die in Avengers: Doomsday? | 2.89 | -2.00 | 0.89 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 1.31 | -0.40 | 0.91 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 1.00 | 0.00 | 1.00 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 0.89 | 0.29 | 1.18 |
| Will Loki die in Avengers: Doomsday? | 2.25 | 1.21 | 3.46 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 0.96 | 10.55 | 11.51 |