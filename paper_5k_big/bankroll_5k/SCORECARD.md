# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $203.38 (pessimistic $98.73, optimistic $249.13).
- **Fill PnL** (marked to mid): $-57.54 on 500 fills, $5,895 traded.
- **Net:** $145.84, pessimistic $41.19. That is about $314 per day (pessimistic $89).
- **Hours with a positive net:** 9 of 13.

- **Open inventory now:** $2,152.34 across 53 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $18.68, pessimistic $-85.97. Inventory at liquidation $2,025.18 against $2,152.34 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.92% (pessimistic +0.82%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 24 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $203.38 (pessimistic $98.73, optimistic $249.13).
- **Fill PnL** (marked to mid): $-57.54 on 500 fills, $5,895 traded.
- **Net:** $145.84, pessimistic $41.19. That is about $314 per day (pessimistic $89).
- **Hours with a positive net:** 9 of 13.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 11.22 | -47.13 | -35.91 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 4.45 | -16.00 | -11.55 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.06 | -14.74 | -10.68 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.50 | -16.27 | -8.77 |
| Will the highest temperature in Hong Kong be 15°C on December 21? | 3.28 | -7.63 | -4.35 |
| Will Spider-Man die in Avengers: Doomsday? | 3.46 | 8.50 | 11.96 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 12.09 | -0.00 | 12.09 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 7.54 | 9.00 | 16.54 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 3.94 | 14.29 | 18.23 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 6.95 | 14.73 | 21.68 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 9.55 | 18.24 | 27.78 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |