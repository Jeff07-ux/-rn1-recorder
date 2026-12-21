# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $94.53 (pessimistic $40.66, optimistic $107.53).
- **Fill PnL** (marked to mid): $90.00 on 191 fills, $2,848 traded.
- **Net:** $184.53, pessimistic $130.66. That is about $873 per day (pessimistic $618).
- **Hours with a positive net:** 5 of 6.

- **Open inventory now:** $1,214.99 across 29 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $111.60, pessimistic $57.73. Inventory at liquidation $1,142.06 against $1,214.99 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.69% (pessimistic +2.61%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $3,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $94.53 (pessimistic $40.66, optimistic $107.53).
- **Fill PnL** (marked to mid): $90.00 on 191 fills, $2,848 traded.
- **Net:** $184.53, pessimistic $130.66. That is about $873 per day (pessimistic $618).
- **Hours with a positive net:** 5 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 22.55 | 7.53 | 30.08 | 16.36 | -0.43 | 216 |
| 20261221/01 | 23 | 39 | 17.36 | -16.90 | 0.46 | -9.19 | +0.12 | 579 |
| 20261221/02 | 30 | 29 | 16.75 | -22.40 | -5.66 | -15.37 | -2.19 | 807 |
| 20261221/03 | 29 | 34 | 19.35 | 111.48 | 130.83 | 119.89 | -3.74 | 1,224 |
| 20261221/04 | 33 | 26 | 12.53 | 8.72 | 21.25 | 14.34 | -1.43 | 1,197 |
| 20261221/04 | 36 | 39 | 6.00 | 1.56 | 7.56 | 4.64 | -2.44 | 1,215 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 1.31 | -7.50 | -6.19 |
| Will the highest temperature in Busan be 8°C on December 21? | 2.92 | -6.23 | -3.31 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.80 | -4.00 | -3.20 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.00 | -2.46 | -2.46 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.19 | -1.89 | -1.69 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 1.15 | -1.39 | -0.24 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 5.75 | 0.00 | 5.75 |
| Spread: Rams (-4.5) | 7.09 | 0.00 | 7.09 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 2.49 | 5.43 | 7.93 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 2.90 | 11.09 | 13.99 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.90 | 16.63 | 17.53 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 3.59 | 30.84 | 34.43 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 7.93 | 29.64 | 37.57 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |