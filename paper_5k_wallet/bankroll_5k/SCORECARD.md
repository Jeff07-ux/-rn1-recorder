# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $124.86 (pessimistic $60.18, optimistic $143.84).
- **Fill PnL** (marked to mid): $37.15 on 123 fills, $3,146 traded.
- **Net:** $162.01, pessimistic $97.34. That is about $764 per day (pessimistic $459).
- **Hours with a positive net:** 6 of 6.

- **Open inventory now:** $1,128.32 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $85.56, pessimistic $20.89. Inventory at liquidation $1,051.87 against $1,128.32 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.24% (pessimistic +1.95%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 26 markets with about $2,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $124.86 (pessimistic $60.18, optimistic $143.84).
- **Fill PnL** (marked to mid): $37.15 on 123 fills, $3,146 traded.
- **Net:** $162.01, pessimistic $97.34. That is about $764 per day (pessimistic $459).
- **Hours with a positive net:** 6 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 29 | 23.86 | 2.27 | 26.13 | 10.75 | -1.07 | 383 |
| 20261220/23 | 12 | 8 | 15.36 | -1.60 | 13.76 | 8.52 | -3.81 | 417 |
| 20261220/23 | 18 | 12 | 34.02 | -5.02 | 29.00 | 15.42 | -4.76 | 565 |
| 20261221/00 | 14 | 23 | 21.47 | 52.08 | 73.56 | 60.41 | -0.47 | 593 |
| 20261221/01 | 21 | 29 | 15.20 | -1.60 | 13.60 | 4.98 | -0.12 | 1,001 |
| 20261221/02 | 26 | 22 | 14.95 | -8.98 | 5.97 | -2.75 | -2.47 | 1,128 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Jets vs. Cardinals | 0.00 | -11.87 | -11.87 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.79 | -13.74 | -9.94 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.09 | -10.52 | -8.43 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 5.35 | -12.96 | -7.61 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 0.49 | -6.00 | -5.51 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.76 | -1.44 | -0.68 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.03 | 0.00 | 0.03 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 3.98 | 0.00 | 3.98 |
| Jets vs. Cardinals: O/U 42.5 | 5.69 | 0.00 | 5.69 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 7.13 | 0.03 | 7.16 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.59 | 13.56 | 14.15 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 18.34 | 0.00 | 18.34 |
| Will Spider-Man die in Avengers: Doomsday? | 7.19 | 41.29 | 48.48 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 9.89 | 43.10 | 52.99 |