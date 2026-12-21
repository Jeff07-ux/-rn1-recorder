# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $110.69 (pessimistic $50.79, optimistic $131.90).
- **Fill PnL** (marked to mid): $11.68 on 282 fills, $3,607 traded.
- **Net:** $122.37, pessimistic $62.46. That is about $484 per day (pessimistic $247).
- **Hours with a positive net:** 5 of 7.

- **Open inventory now:** $1,758.98 across 35 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-36.65, pessimistic $-96.56. Inventory at liquidation $1,599.96 against $1,758.98 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.45% (pessimistic +1.25%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 32 markets with about $3,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $110.69 (pessimistic $50.79, optimistic $131.90).
- **Fill PnL** (marked to mid): $11.68 on 282 fills, $3,607 traded.
- **Net:** $122.37, pessimistic $62.46. That is about $484 per day (pessimistic $247).
- **Hours with a positive net:** 5 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 23 | 40 | 17.40 | 8.06 | 25.46 | 15.79 | +0.11 | 441 |
| 20261221/02 | 30 | 22 | 15.94 | -14.02 | 1.91 | -7.37 | -2.93 | 661 |
| 20261221/03 | 27 | 33 | 18.99 | 66.19 | 85.18 | 74.53 | -4.08 | 1,027 |
| 20261221/04 | 33 | 23 | 12.21 | -16.31 | -4.10 | -10.80 | -1.69 | 989 |
| 20261221/04 | 38 | 39 | 6.20 | -4.79 | 1.41 | -1.64 | -2.44 | 1,166 |
| 20261221/05 | 38 | 66 | 22.67 | -3.29 | 19.38 | 7.17 | -0.20 | 1,414 |
| 20261221/06 | 32 | 59 | 17.29 | -24.16 | -6.87 | -15.21 | -1.57 | 1,759 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 1.34 | -28.86 | -27.51 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.64 | -13.38 | -12.74 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 2.31 | -7.97 | -5.66 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 2.20 | -7.50 | -5.30 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.25 | -4.89 | -4.63 |
| Will the highest temperature in Busan be 8°C on December 21? | 3.97 | -6.13 | -2.16 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 8.08 | 0.00 | 8.08 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 3.55 | 5.84 | 9.39 |
| Will the highest temperature in Beijing be 4°C on December 21? | 1.14 | 9.58 | 10.73 |
| Will Spider-Man die in Avengers: Doomsday? | 2.13 | 11.83 | 13.96 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 3.90 | 20.36 | 24.26 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 8.17 | 19.58 | 27.75 |
| Will the highest temperature in Singapore be 32°C on December 21? | 1.87 | 29.28 | 31.16 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |