# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $86.84 (pessimistic $36.39, optimistic $97.94).
- **Fill PnL** (marked to mid): $90.58 on 187 fills, $2,839 traded.
- **Net:** $177.42, pessimistic $126.97. That is about $840 per day (pessimistic $601).
- **Hours with a positive net:** 5 of 6.

- **Open inventory now:** $1,206.15 across 29 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $108.66, pessimistic $58.21. Inventory at liquidation $1,137.39 against $1,206.15 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.55% (pessimistic +2.54%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $3,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $86.84 (pessimistic $36.39, optimistic $97.94).
- **Fill PnL** (marked to mid): $90.58 on 187 fills, $2,839 traded.
- **Net:** $177.42, pessimistic $126.97. That is about $840 per day (pessimistic $601).
- **Hours with a positive net:** 5 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 21.67 | 7.53 | 29.20 | 15.96 | -0.43 | 216 |
| 20261221/01 | 23 | 38 | 16.38 | -15.90 | 0.48 | -8.60 | +0.19 | 579 |
| 20261221/02 | 30 | 29 | 14.79 | -22.40 | -7.61 | -16.26 | -2.19 | 807 |
| 20261221/03 | 29 | 34 | 16.91 | 111.48 | 128.39 | 118.11 | -3.74 | 1,224 |
| 20261221/04 | 33 | 25 | 11.69 | 9.84 | 21.53 | 14.97 | -1.45 | 1,196 |
| 20261221/04 | 36 | 37 | 5.40 | 0.02 | 5.42 | 2.79 | -2.34 | 1,206 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 1.31 | -7.50 | -6.19 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.48 | -4.00 | -3.52 |
| Will the highest temperature in Busan be 8°C on December 21? | 2.92 | -5.55 | -2.63 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.00 | -2.46 | -2.46 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.16 | -1.89 | -1.73 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.88 | -1.39 | -0.51 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 5.75 | 0.00 | 5.75 |
| Spread: Rams (-4.5) | 6.91 | 0.00 | 6.91 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 2.49 | 5.43 | 7.93 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 2.87 | 11.09 | 13.96 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.89 | 16.63 | 17.52 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 3.49 | 30.84 | 34.32 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 7.04 | 29.64 | 36.69 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |