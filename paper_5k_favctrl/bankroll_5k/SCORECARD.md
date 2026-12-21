# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $134.79 (pessimistic $60.16, optimistic $154.83).
- **Fill PnL** (marked to mid): $63.52 on 324 fills, $4,389 traded.
- **Net:** $198.31, pessimistic $123.68. That is about $673 per day (pessimistic $420).
- **Hours with a positive net:** 6 of 8.

- **Open inventory now:** $2,011.45 across 36 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $36.53, pessimistic $-38.10. Inventory at liquidation $1,849.67 against $2,011.45 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.97% (pessimistic +2.47%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 32 markets with about $3,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $134.79 (pessimistic $60.16, optimistic $154.83).
- **Fill PnL** (marked to mid): $63.52 on 324 fills, $4,389 traded.
- **Net:** $198.31, pessimistic $123.68. That is about $673 per day (pessimistic $420).
- **Hours with a positive net:** 6 of 8.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 22.55 | 7.53 | 30.08 | 16.36 | -0.43 | 216 |
| 20261221/01 | 23 | 39 | 17.36 | -16.90 | 0.46 | -9.19 | +0.12 | 579 |
| 20261221/02 | 30 | 29 | 16.75 | -22.40 | -5.66 | -15.37 | -2.19 | 807 |
| 20261221/03 | 29 | 34 | 19.35 | 111.48 | 130.83 | 119.89 | -3.74 | 1,224 |
| 20261221/04 | 33 | 26 | 12.53 | 8.72 | 21.25 | 14.34 | -1.43 | 1,197 |
| 20261221/04 | 36 | 39 | 6.00 | 1.56 | 7.56 | 4.64 | -2.44 | 1,215 |
| 20261221/05 | 38 | 68 | 22.67 | -0.90 | 21.77 | 9.49 | -0.11 | 1,592 |
| 20261221/06 | 32 | 65 | 17.60 | -25.58 | -7.98 | -16.46 | -2.73 | 2,011 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 1.34 | -28.86 | -27.51 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.64 | -13.38 | -12.74 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 2.31 | -7.97 | -5.66 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 2.20 | -7.50 | -5.30 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.25 | -4.89 | -4.63 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 8.08 | 0.00 | 8.08 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 3.94 | 5.81 | 9.75 |
| Will the highest temperature in Beijing be 4°C on December 21? | 1.14 | 9.58 | 10.73 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 5.45 | 23.60 | 29.05 |
| Will the highest temperature in Singapore be 32°C on December 21? | 1.87 | 29.28 | 31.16 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 5.47 | 29.94 | 35.41 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 9.43 | 27.48 | 36.91 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |