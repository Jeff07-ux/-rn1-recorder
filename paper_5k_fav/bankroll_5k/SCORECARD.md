# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 20 (17.2 h of data).
- **Reward:** $297.50 (pessimistic $141.59, optimistic $368.67).
- **Fill PnL** (marked to mid): $-260.21 on 762 fills, $9,278 traded.
- **Net:** $37.30, pessimistic $-118.61. That is about $52 per day (pessimistic $-165).
- **Hours with a positive net:** 16 of 20.

- **Open inventory now:** $2,546.90 across 71 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-174.44, pessimistic $-330.35. Inventory at liquidation $2,335.16 against $2,546.90 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.75% (pessimistic -2.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 31 markets with about $3,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 20 (17.2 h of data).
- **Reward:** $297.50 (pessimistic $141.59, optimistic $368.67).
- **Fill PnL** (marked to mid): $-260.21 on 762 fills, $9,278 traded.
- **Net:** $37.30, pessimistic $-118.61. That is about $52 per day (pessimistic $-165).
- **Hours with a positive net:** 16 of 20.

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
| 20261221/09 | 28 | 25 | 18.12 | -13.30 | 4.82 | -2.75 | +0.09 | 2,283 |
| 20261221/10 | 21 | 2 | 1.09 | 11.68 | 12.77 | 12.20 | -1.00 | 2,300 |
| 20261221/10 | 38 | 35 | 21.97 | -15.30 | 6.66 | -2.84 | -1.51 | 2,401 |
| 20261221/11 | 23 | 21 | 12.54 | 21.91 | 34.45 | 27.91 | -2.19 | 2,443 |
| 20261221/12 | 30 | 39 | 15.70 | -4.25 | 11.45 | 4.82 | +0.17 | 2,326 |
| 20261221/13 | 31 | 80 | 14.66 | -8.44 | 6.22 | -1.37 | -0.68 | 2,578 |
| 20261221/14 | 31 | 43 | 20.39 | -9.37 | 11.02 | -0.15 | -0.25 | 2,705 |
| 20261221/15 | 24 | 15 | 11.71 | 9.00 | 20.72 | 14.20 | -1.79 | 2,653 |
| 20261221/15 | 28 | 18 | 10.34 | -250.01 | -239.67 | -243.97 | +0.42 | 2,631 |
| 20261221/16 | 31 | 48 | 14.99 | 16.08 | 31.07 | 22.59 | -5.84 | 2,547 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 21.60 | -110.56 | -88.96 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 15.09 | -93.05 | -77.96 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.53 | -57.01 | -56.48 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 10.96 | -49.02 | -38.07 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.64 | -16.00 | -15.36 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.03 | -14.74 | -10.71 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 5.97 | -16.00 | -10.03 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 5.77 | 8.63 | 14.39 |
| Will the highest temperature in Los Angeles be between 62°F and 63°F on December | 2.20 | 16.08 | 18.28 |
| Will the highest temperature in London be 9°C on December 21? | 4.36 | 14.66 | 19.03 |
| Will Donald Trump post 80-99 Truth Social posts from December 15 to December 22, | 6.53 | 14.60 | 21.14 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 9.24 | 12.25 | 21.48 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 12.30 | 15.00 | 27.30 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |