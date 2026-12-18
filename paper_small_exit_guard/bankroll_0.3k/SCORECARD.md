# Paper trading: rewards bot, bankroll $300 (forward test)

Strategy: `paper_rw_1back_jump_small_exitguard`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $60, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/00.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $19.97 (pessimistic $9.17, optimistic $27.17).
- **Fill PnL** (marked to mid): $-5.88 on 174 fills, $1,306 traded.
- **Net:** $14.09, pessimistic $3.30. That is about $83 per day (pessimistic $19).
- **Hours with a positive net:** 3 of 5.

- **Open inventory now:** $101.47 across 9 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $300, fixed (profits not reinvested). Net since start = +4.70% (pessimistic +1.10%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $425 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $19.97 (pessimistic $9.17, optimistic $27.17).
- **Fill PnL** (marked to mid): $-5.88 on 174 fills, $1,306 traded.
- **Net:** $14.09, pessimistic $3.30. That is about $83 per day (pessimistic $19).
- **Hours with a positive net:** 3 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/00 | 12 | 27 | 2.54 | 7.19 | 9.73 | 8.18 | +1.38 | 92 |
| 20261218/01 | 6 | 7 | 2.38 | 1.15 | 3.54 | 2.17 | -0.33 | 111 |
| 20261218/02 | 9 | 13 | 1.67 | -6.13 | -4.46 | -5.38 | -1.14 | 162 |
| 20261218/02 | 8 | 55 | 5.01 | 7.14 | 12.15 | 9.71 | -0.48 | 32 |
| 20261218/03 | 14 | 72 | 8.37 | -15.23 | -6.87 | -11.39 | -0.47 | 101 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Hong Kong be 21°C on December 18? | 0.58 | -4.56 | -3.99 |
| Will the highest temperature in Tokyo be 17°C on December 18? | 1.00 | -2.85 | -1.85 |
| Will the highest temperature in Busan be 9°C on December 18? | 0.84 | -2.18 | -1.34 |
| Will the highest temperature in Shanghai be 9°C on December 18? | 0.51 | -1.81 | -1.29 |
| Will "The Murder of JonBenét Ramsey: Limited Series" be the top US Netflix show  | 0.02 | 0.00 | 0.02 |
| Will "Avengers: Doomsday" score at least 39 on the Rotten Tomatoes Tomatometer? | 0.04 | 0.00 | 0.04 |
| Will "Avengers: Doomsday" score at least 42 on the Rotten Tomatoes Tomatometer? | 0.05 | 0.00 | 0.05 |
| Will Mexico’s November unemployment rate be between 2.9% and 3.0%? | 0.09 | 0.00 | 0.09 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.39 | 0.00 | 0.39 |
| Shipping targeted in Hormuz on December 18, 2026? | 0.75 | 0.00 | 0.75 |
| Will the highest temperature in Wellington be 20°C on December 18? | 0.80 | 0.00 | 0.80 |
| Will "Zero A.D." gross at least $3M on its 2nd weekend? | 1.43 | -0.40 | 1.03 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be less than 355m? | 1.70 | 0.30 | 2.00 |
| Will Spider-Man die in Avengers: Doomsday? | 4.62 | -0.96 | 3.67 |
| Will Elon Musk post 300-319 tweets from December 11 to December 18, 2026? | 1.40 | 3.20 | 4.59 |
| Will Loki die in Avengers: Doomsday? | 4.47 | 3.38 | 7.86 |