# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $70.73 (pessimistic $31.37, optimistic $84.29).
- **Fill PnL** (marked to mid): $39.13 on 157 fills, $2,257 traded.
- **Net:** $109.86, pessimistic $70.50. That is about $648 per day (pessimistic $416).
- **Hours with a positive net:** 4 of 5.

- **Open inventory now:** $1,165.52 across 28 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $28.30, pessimistic $-11.06. Inventory at liquidation $1,083.96 against $1,165.52 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.20% (pessimistic +1.41%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $70.73 (pessimistic $31.37, optimistic $84.29).
- **Fill PnL** (marked to mid): $39.13 on 157 fills, $2,257 traded.
- **Net:** $109.86, pessimistic $70.50. That is about $648 per day (pessimistic $416).
- **Hours with a positive net:** 4 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 23 | 40 | 17.40 | 8.06 | 25.46 | 15.79 | +0.11 | 441 |
| 20261221/02 | 30 | 22 | 15.94 | -14.02 | 1.91 | -7.37 | -2.93 | 661 |
| 20261221/03 | 27 | 33 | 18.99 | 66.19 | 85.18 | 74.53 | -4.08 | 1,027 |
| 20261221/04 | 33 | 23 | 12.21 | -16.31 | -4.10 | -10.80 | -1.69 | 989 |
| 20261221/04 | 38 | 39 | 6.20 | -4.79 | 1.41 | -1.64 | -2.44 | 1,166 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 1.31 | -7.50 | -6.19 |
| Will the highest temperature in Busan be 8°C on December 21? | 2.92 | -6.23 | -3.31 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.80 | -4.00 | -3.20 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.00 | -2.46 | -2.46 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.19 | -1.89 | -1.69 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 0.11 | -1.00 | -0.89 |
| Will the highest temperature in Houston be between 60°F and 61°F on December 20? | 4.70 | -0.13 | 4.57 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 5.75 | 0.00 | 5.75 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 2.11 | 5.26 | 7.36 |
| Will Spider-Man die in Avengers: Doomsday? | 1.42 | 6.36 | 7.78 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 1.36 | 8.34 | 9.70 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.90 | 16.63 | 17.53 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 6.67 | 21.47 | 28.13 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |