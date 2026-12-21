# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $33.33 (pessimistic $14.38, optimistic $40.56).
- **Fill PnL** (marked to mid): $-5.96 on 62 fills, $1,224 traded.
- **Net:** $27.37, pessimistic $8.42. That is about $328 per day (pessimistic $101).
- **Hours with a positive net:** 2 of 2.

- **Open inventory now:** $660.62 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-40.51, pessimistic $-59.46. Inventory at liquidation $592.74 against $660.62 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.55% (pessimistic +0.17%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 30 markets with about $3,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $33.33 (pessimistic $14.38, optimistic $40.56).
- **Fill PnL** (marked to mid): $-5.96 on 62 fills, $1,224 traded.
- **Net:** $27.37, pessimistic $8.42. That is about $328 per day (pessimistic $101).
- **Hours with a positive net:** 2 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 23 | 40 | 17.40 | 8.06 | 25.46 | 15.79 | +0.11 | 441 |
| 20261221/02 | 30 | 22 | 15.94 | -14.02 | 1.91 | -7.37 | -2.93 | 661 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 1.44 | -18.50 | -17.06 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 0.49 | -6.00 | -5.51 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.23 | -0.82 | -0.59 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 0.00 | 0.00 | 0.00 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.54 | 0.00 | 1.54 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.56 | 0.00 | 1.56 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 1.48 | 0.54 | 2.02 |
| Will the highest temperature in Houston be between 60°F and 61°F on December 20? | 2.73 | -0.21 | 2.52 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 2.80 | 0.00 | 2.80 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 3.99 | 0.00 | 3.99 |
| Will Spider-Man die in Avengers: Doomsday? | 0.93 | 8.75 | 9.68 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.59 | 13.56 | 14.15 |