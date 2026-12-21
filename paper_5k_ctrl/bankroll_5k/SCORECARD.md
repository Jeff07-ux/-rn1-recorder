# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $133.87 (pessimistic $65.58, optimistic $155.15).
- **Fill PnL** (marked to mid): $29.14 on 146 fills, $3,470 traded.
- **Net:** $163.01, pessimistic $94.72. That is about $769 per day (pessimistic $447).
- **Hours with a positive net:** 5 of 6.

- **Open inventory now:** $1,152.74 across 20 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $57.16, pessimistic $-11.13. Inventory at liquidation $1,046.89 against $1,152.74 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.26% (pessimistic +1.89%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 27 markets with about $2,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $133.87 (pessimistic $65.58, optimistic $155.15).
- **Fill PnL** (marked to mid): $29.14 on 146 fills, $3,470 traded.
- **Net:** $163.01, pessimistic $94.72. That is about $769 per day (pessimistic $447).
- **Hours with a positive net:** 5 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 30 | 26.53 | 1.56 | 28.08 | 10.93 | -1.08 | 377 |
| 20261220/23 | 12 | 8 | 15.39 | -1.60 | 13.80 | 8.54 | -3.81 | 411 |
| 20261220/23 | 18 | 18 | 38.04 | -3.08 | 34.96 | 20.67 | -4.35 | 583 |
| 20261221/00 | 14 | 24 | 22.07 | 55.57 | 77.64 | 64.15 | -0.43 | 627 |
| 20261221/01 | 22 | 39 | 16.42 | -5.09 | 11.33 | 2.20 | +0.16 | 928 |
| 20261221/02 | 27 | 27 | 15.42 | -18.22 | -2.80 | -11.77 | -2.22 | 1,153 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 5.35 | -19.96 | -14.61 |
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.09 | -10.52 | -8.43 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 0.49 | -6.00 | -5.51 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.14 | -5.04 | -0.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 3.98 | 0.00 | 3.98 |
| Jets vs. Cardinals: O/U 42.5 | 5.69 | 0.00 | 5.69 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 7.13 | 0.03 | 7.16 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.59 | 13.56 | 14.15 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 22.14 | 0.00 | 22.14 |
| Will Spider-Man die in Avengers: Doomsday? | 7.45 | 31.72 | 39.17 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 10.39 | 43.10 | 53.49 |