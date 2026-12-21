# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $154.26 (pessimistic $74.26, optimistic $176.67).
- **Fill PnL** (marked to mid): $98.38 on 173 fills, $3,904 traded.
- **Net:** $252.65, pessimistic $172.64. That is about $996 per day (pessimistic $681).
- **Hours with a positive net:** 6 of 7.

- **Open inventory now:** $1,533.42 across 25 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $180.45, pessimistic $100.44. Inventory at liquidation $1,461.22 against $1,533.42 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +5.05% (pessimistic +3.45%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 29 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $154.26 (pessimistic $74.26, optimistic $176.67).
- **Fill PnL** (marked to mid): $98.38 on 173 fills, $3,904 traded.
- **Net:** $252.65, pessimistic $172.64. That is about $996 per day (pessimistic $681).
- **Hours with a positive net:** 6 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 30 | 26.53 | 1.56 | 28.08 | 10.93 | -1.08 | 377 |
| 20261220/23 | 12 | 8 | 15.39 | -1.60 | 13.80 | 8.54 | -3.81 | 411 |
| 20261220/23 | 18 | 18 | 38.04 | -3.08 | 34.96 | 20.67 | -4.35 | 583 |
| 20261221/00 | 14 | 24 | 22.07 | 55.57 | 77.64 | 64.15 | -0.43 | 627 |
| 20261221/01 | 22 | 39 | 16.42 | -5.09 | 11.33 | 2.20 | +0.16 | 928 |
| 20261221/02 | 27 | 27 | 15.42 | -18.22 | -2.80 | -11.77 | -2.22 | 1,153 |
| 20261221/03 | 29 | 27 | 20.39 | 69.24 | 89.64 | 77.93 | -2.76 | 1,533 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 0.83 | -7.50 | -6.67 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -6.61 | -3.86 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 1.74 | -3.50 | -1.76 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.14 | -5.04 | -0.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.42 | -1.20 | -0.78 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.87 | 2.61 | 14.49 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 7.24 | 8.44 | 15.68 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 22.14 | 0.00 | 22.14 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.72 | 22.79 | 23.51 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 5.43 | 21.38 | 26.81 |
| Will Spider-Man die in Avengers: Doomsday? | 7.74 | 28.00 | 35.74 |
| Lions vs. Vikings: O/U 46.5 | 3.50 | 47.95 | 51.45 |