# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 9 (7.2 h of data).
- **Reward:** $161.31 (pessimistic $76.67, optimistic $185.80).
- **Fill PnL** (marked to mid): $75.32 on 214 fills, $4,123 traded.
- **Net:** $236.62, pessimistic $151.99. That is about $794 per day (pessimistic $510).
- **Hours with a positive net:** 9 of 9.

- **Open inventory now:** $1,423.84 across 30 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $162.47, pessimistic $77.84. Inventory at liquidation $1,349.69 against $1,423.84 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +4.73% (pessimistic +3.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 35 markets with about $3,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (7.2 h of data).
- **Reward:** $161.31 (pessimistic $76.67, optimistic $185.80).
- **Fill PnL** (marked to mid): $75.32 on 214 fills, $4,123 traded.
- **Net:** $236.62, pessimistic $151.99. That is about $794 per day (pessimistic $510).
- **Hours with a positive net:** 9 of 9.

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
| 20261221/04 | 32 | 26 | 11.91 | 0.08 | 11.99 | 5.39 | -1.43 | 1,342 |
| 20261221/04 | 35 | 39 | 5.65 | -3.45 | 2.20 | -0.55 | -2.44 | 1,424 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Jets vs. Cardinals | 0.00 | -11.87 | -11.87 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.79 | -13.74 | -9.94 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 1.31 | -7.50 | -6.19 |
| Will the highest temperature in Busan be 8°C on December 21? | 2.87 | -6.23 | -3.36 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.71 | -4.00 | -3.29 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.00 | -2.46 | -2.46 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.12 | -1.89 | -1.76 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 5.73 | 4.34 | 10.07 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.90 | 16.63 | 17.53 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 18.34 | 0.00 | 18.34 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 8.27 | 12.67 | 20.94 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 12.43 | 18.69 | 31.11 |
| Will Spider-Man die in Avengers: Doomsday? | 7.68 | 38.36 | 46.04 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |