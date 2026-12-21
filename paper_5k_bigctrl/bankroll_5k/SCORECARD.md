# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 16 (14.2 h of data).
- **Reward:** $258.07 (pessimistic $126.18, optimistic $324.79).
- **Fill PnL** (marked to mid): $-92.32 on 703 fills, $7,591 traded.
- **Net:** $165.75, pessimistic $33.86. That is about $281 per day (pessimistic $57).
- **Hours with a positive net:** 12 of 16.

- **Open inventory now:** $2,467.28 across 66 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $13.11, pessimistic $-118.78. Inventory at liquidation $2,314.64 against $2,467.28 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.32% (pessimistic +0.68%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 31 markets with about $3,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 16 (14.2 h of data).
- **Reward:** $258.07 (pessimistic $126.18, optimistic $324.79).
- **Fill PnL** (marked to mid): $-92.32 on 703 fills, $7,591 traded.
- **Net:** $165.75, pessimistic $33.86. That is about $281 per day (pessimistic $57).
- **Hours with a positive net:** 12 of 16.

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
| 20261221/07 | 32 | 81 | 19.09 | -6.47 | 12.62 | 2.57 | -1.97 | 1,687 |
| 20261221/08 | 28 | 50 | 14.62 | -64.75 | -50.13 | -58.10 | -1.76 | 1,839 |
| 20261221/09 | 29 | 26 | 19.84 | -11.12 | 8.71 | 0.24 | +0.08 | 1,936 |
| 20261221/10 | 21 | 2 | 1.23 | 10.52 | 11.75 | 11.09 | -1.00 | 1,952 |
| 20261221/10 | 40 | 37 | 24.24 | -27.11 | -2.87 | -13.38 | -1.51 | 2,070 |
| 20261221/11 | 24 | 22 | 13.66 | 29.72 | 43.39 | 36.31 | -1.63 | 2,152 |
| 20261221/12 | 31 | 44 | 17.05 | -6.56 | 10.49 | 3.11 | +0.07 | 2,148 |
| 20261221/13 | 33 | 105 | 16.77 | -10.03 | 6.73 | -1.76 | -0.70 | 2,335 |
| 20261221/14 | 31 | 54 | 20.88 | -18.18 | 2.70 | -8.68 | -0.44 | 2,467 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.06 | -14.74 | -10.68 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 5.54 | -16.00 | -10.46 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.50 | -16.27 | -8.77 |
| Will the highest temperature in Munich be 6°C on December 21? | 3.36 | -11.37 | -8.01 |
| Will the highest temperature in London be 9°C on December 21? | 4.34 | 8.50 | 12.85 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 15.86 | 0.80 | 16.66 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 10.21 | 9.00 | 19.21 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 8.16 | 12.47 | 20.63 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 12.23 | 10.95 | 23.18 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 5.19 | 18.90 | 24.09 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |