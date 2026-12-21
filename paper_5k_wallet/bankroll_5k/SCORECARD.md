# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $230.82 (pessimistic $110.04, optimistic $272.21).
- **Fill PnL** (marked to mid): $21.65 on 468 fills, $6,984 traded.
- **Net:** $252.48, pessimistic $131.69. That is about $543 per day (pessimistic $283).
- **Hours with a positive net:** 12 of 13.

- **Open inventory now:** $2,246.84 across 42 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $145.44, pessimistic $24.65. Inventory at liquidation $2,139.80 against $2,246.84 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +5.05% (pessimistic +2.63%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 27 markets with about $2,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $230.82 (pessimistic $110.04, optimistic $272.21).
- **Fill PnL** (marked to mid): $21.65 on 468 fills, $6,984 traded.
- **Net:** $252.48, pessimistic $131.69. That is about $543 per day (pessimistic $283).
- **Hours with a positive net:** 12 of 13.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 29 | 23.86 | 2.27 | 26.13 | 10.75 | -1.07 | 383 |
| 20261220/23 | 12 | 8 | 15.36 | -1.60 | 13.76 | 8.52 | -3.81 | 417 |
| 20261220/23 | 18 | 12 | 34.02 | -5.02 | 29.00 | 15.42 | -4.76 | 565 |
| 20261221/00 | 14 | 23 | 21.47 | 52.08 | 73.56 | 60.41 | -0.47 | 593 |
| 20261221/01 | 21 | 29 | 15.20 | -1.60 | 13.60 | 4.98 | -0.12 | 1,001 |
| 20261221/02 | 26 | 22 | 14.95 | -8.98 | 5.97 | -2.75 | -2.47 | 1,128 |
| 20261221/03 | 28 | 26 | 18.90 | 41.53 | 60.43 | 49.81 | -2.74 | 1,496 |
| 20261221/04 | 32 | 26 | 11.91 | 0.08 | 11.99 | 5.39 | -1.43 | 1,342 |
| 20261221/04 | 35 | 39 | 5.65 | -3.45 | 2.20 | -0.55 | -2.44 | 1,424 |
| 20261221/05 | 36 | 68 | 21.44 | -9.40 | 12.04 | 0.43 | -0.11 | 1,719 |
| 20261221/06 | 31 | 65 | 17.00 | -14.54 | 2.46 | -5.58 | -2.73 | 2,078 |
| 20261221/07 | 29 | 78 | 17.36 | 31.33 | 48.69 | 39.73 | -2.00 | 2,020 |
| 20261221/08 | 27 | 43 | 13.72 | -61.05 | -47.33 | -54.88 | -1.85 | 2,247 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.38 | -49.54 | -46.16 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.99 | -15.37 | -13.38 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 2.92 | -15.00 | -12.08 |
| Jets vs. Cardinals | 0.00 | -11.87 | -11.87 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.79 | -13.74 | -9.94 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.26 | -16.27 | -9.01 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 2.70 | 13.77 | 16.48 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 18.34 | 0.00 | 18.34 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.08 | 14.48 | 28.56 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 15.60 | 16.54 | 32.14 |
| Will Spider-Man die in Avengers: Doomsday? | 9.02 | 44.01 | 53.04 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.65 | 54.71 | 57.36 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |