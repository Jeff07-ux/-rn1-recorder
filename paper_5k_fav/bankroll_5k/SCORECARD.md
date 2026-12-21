# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 10 (9.1 h of data).
- **Reward:** $155.99 (pessimistic $68.96, optimistic $183.41).
- **Fill PnL** (marked to mid): $-18.21 on 436 fills, $5,720 traded.
- **Net:** $137.78, pessimistic $50.75. That is about $365 per day (pessimistic $134).
- **Hours with a positive net:** 7 of 10.

- **Open inventory now:** $2,134.98 across 41 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $29.32, pessimistic $-57.71. Inventory at liquidation $2,026.52 against $2,134.98 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.76% (pessimistic +1.01%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 28 markets with about $2,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 10 (9.1 h of data).
- **Reward:** $155.99 (pessimistic $68.96, optimistic $183.41).
- **Fill PnL** (marked to mid): $-18.21 on 436 fills, $5,720 traded.
- **Net:** $137.78, pessimistic $50.75. That is about $365 per day (pessimistic $134).
- **Hours with a positive net:** 7 of 10.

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
| 20261221/07 | 30 | 77 | 17.53 | -11.73 | 5.80 | -3.34 | -1.97 | 1,953 |
| 20261221/08 | 28 | 43 | 13.41 | -68.79 | -55.38 | -62.76 | -1.94 | 2,135 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 10.23 | -30.25 | -20.02 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.64 | -16.00 | -15.36 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 2.15 | -16.87 | -14.71 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 2.92 | -15.00 | -12.08 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 1.59 | -10.60 | -9.00 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.48 | -16.27 | -8.79 |
| Will the highest temperature in Beijing be 4°C on December 21? | 1.14 | 9.58 | 10.73 |
| Will the highest temperature in Seoul (Incheon) be 3°C on December 21? | 2.81 | 9.58 | 12.39 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 5.03 | 8.21 | 13.24 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 2.69 | 13.28 | 15.97 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 8.89 | 13.12 | 22.01 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 8.69 | 24.46 | 33.15 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |