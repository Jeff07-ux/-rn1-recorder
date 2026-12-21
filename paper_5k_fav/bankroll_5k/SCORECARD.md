# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $125.05 (pessimistic $54.53, optimistic $142.91).
- **Fill PnL** (marked to mid): $62.31 on 316 fills, $4,357 traded.
- **Net:** $187.36, pessimistic $116.84. That is about $636 per day (pessimistic $397).
- **Hours with a positive net:** 6 of 8.

- **Open inventory now:** $2,036.07 across 36 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $30.58, pessimistic $-39.94. Inventory at liquidation $1,879.29 against $2,036.07 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.75% (pessimistic +2.34%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 32 markets with about $3,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $125.05 (pessimistic $54.53, optimistic $142.91).
- **Fill PnL** (marked to mid): $62.31 on 316 fills, $4,357 traded.
- **Net:** $187.36, pessimistic $116.84. That is about $636 per day (pessimistic $397).
- **Hours with a positive net:** 6 of 8.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 21.67 | 7.53 | 29.20 | 15.96 | -0.43 | 216 |
| 20261221/01 | 23 | 38 | 16.38 | -15.90 | 0.48 | -8.60 | +0.19 | 579 |
| 20261221/02 | 30 | 29 | 14.79 | -22.40 | -7.61 | -16.26 | -2.19 | 807 |
| 20261221/03 | 29 | 34 | 16.91 | 111.48 | 128.39 | 118.11 | -3.74 | 1,224 |
| 20261221/04 | 33 | 25 | 11.69 | 9.84 | 21.53 | 14.97 | -1.45 | 1,196 |
| 20261221/04 | 36 | 37 | 5.40 | 0.02 | 5.42 | 2.79 | -2.34 | 1,206 |
| 20261221/05 | 38 | 65 | 21.39 | -0.08 | 21.31 | 9.51 | -0.03 | 1,562 |
| 20261221/06 | 32 | 64 | 16.82 | -28.19 | -11.37 | -19.64 | -2.63 | 2,036 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 1.33 | -28.86 | -27.52 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.64 | -16.00 | -15.36 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.61 | -13.38 | -12.76 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 1.59 | -10.60 | -9.00 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 2.20 | -7.50 | -5.30 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.15 | -4.89 | -4.73 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 8.08 | 0.00 | 8.08 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 3.94 | 5.81 | 9.75 |
| Will the highest temperature in Beijing be 4°C on December 21? | 1.14 | 9.58 | 10.73 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 5.39 | 23.60 | 28.99 |
| Will the highest temperature in Singapore be 32°C on December 21? | 1.87 | 29.28 | 31.16 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 5.36 | 29.94 | 35.30 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 8.54 | 27.48 | 36.02 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |