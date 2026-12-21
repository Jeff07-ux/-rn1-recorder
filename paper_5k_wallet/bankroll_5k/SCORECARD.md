# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $143.75 (pessimistic $68.46, optimistic $164.43).
- **Fill PnL** (marked to mid): $78.69 on 149 fills, $3,573 traded.
- **Net:** $222.44, pessimistic $147.15. That is about $877 per day (pessimistic $580).
- **Hours with a positive net:** 7 of 7.

- **Open inventory now:** $1,496.43 across 24 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $159.25, pessimistic $83.96. Inventory at liquidation $1,433.24 against $1,496.43 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +4.45% (pessimistic +2.94%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 28 markets with about $3,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $143.75 (pessimistic $68.46, optimistic $164.43).
- **Fill PnL** (marked to mid): $78.69 on 149 fills, $3,573 traded.
- **Net:** $222.44, pessimistic $147.15. That is about $877 per day (pessimistic $580).
- **Hours with a positive net:** 7 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 29 | 23.86 | 2.27 | 26.13 | 10.75 | -1.07 | 383 |
| 20261220/23 | 12 | 8 | 15.36 | -1.60 | 13.76 | 8.52 | -3.81 | 417 |
| 20261220/23 | 18 | 12 | 34.02 | -5.02 | 29.00 | 15.42 | -4.76 | 565 |
| 20261221/00 | 14 | 23 | 21.47 | 52.08 | 73.56 | 60.41 | -0.47 | 593 |
| 20261221/01 | 21 | 29 | 15.20 | -1.60 | 13.60 | 4.98 | -0.12 | 1,001 |
| 20261221/02 | 26 | 22 | 14.95 | -8.98 | 5.97 | -2.75 | -2.47 | 1,128 |
| 20261221/03 | 28 | 26 | 18.90 | 41.53 | 60.43 | 49.81 | -2.74 | 1,496 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Jets vs. Cardinals | 0.00 | -11.87 | -11.87 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.79 | -13.74 | -9.94 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 0.83 | -7.50 | -6.67 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.74 | -6.61 | -3.87 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 1.74 | -3.50 | -1.76 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.42 | -1.20 | -0.78 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 5.37 | 1.38 | 6.75 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.37 | 2.61 | 13.99 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 7.24 | 8.67 | 15.90 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 18.34 | 0.00 | 18.34 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.72 | 22.79 | 23.51 |
| Will Spider-Man die in Avengers: Doomsday? | 7.48 | 35.41 | 42.88 |
| Lions vs. Vikings: O/U 46.5 | 3.50 | 47.95 | 51.45 |