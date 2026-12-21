# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 20 (17.2 h of data).
- **Reward:** $350.17 (pessimistic $171.38, optimistic $427.61).
- **Fill PnL** (marked to mid): $34.59 on 782 fills, $10,049 traded.
- **Net:** $384.76, pessimistic $205.97. That is about $536 per day (pessimistic $287).
- **Hours with a positive net:** 17 of 20.

- **Open inventory now:** $2,851.98 across 66 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $241.69, pessimistic $62.90. Inventory at liquidation $2,708.91 against $2,851.98 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +7.70% (pessimistic +4.12%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 28 markets with about $3,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 20 (17.2 h of data).
- **Reward:** $350.17 (pessimistic $171.38, optimistic $427.61).
- **Fill PnL** (marked to mid): $34.59 on 782 fills, $10,049 traded.
- **Net:** $384.76, pessimistic $205.97. That is about $536 per day (pessimistic $287).
- **Hours with a positive net:** 17 of 20.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 30 | 26.53 | 1.56 | 28.08 | 10.93 | -1.08 | 377 |
| 20261220/23 | 12 | 8 | 15.39 | -1.60 | 13.80 | 8.54 | -3.81 | 411 |
| 20261220/23 | 18 | 18 | 38.04 | -3.08 | 34.96 | 20.67 | -4.35 | 583 |
| 20261221/00 | 14 | 24 | 22.07 | 55.57 | 77.64 | 64.15 | -0.43 | 627 |
| 20261221/01 | 22 | 39 | 16.42 | -5.09 | 11.33 | 2.20 | +0.16 | 928 |
| 20261221/02 | 27 | 27 | 15.42 | -18.22 | -2.80 | -11.77 | -2.22 | 1,153 |
| 20261221/03 | 29 | 27 | 20.39 | 69.24 | 89.64 | 77.93 | -2.76 | 1,533 |
| 20261221/04 | 31 | 26 | 12.05 | -1.38 | 10.68 | 4.05 | -1.43 | 1,382 |
| 20261221/04 | 35 | 39 | 5.84 | 2.23 | 8.07 | 5.24 | -2.44 | 1,401 |
| 20261221/05 | 37 | 68 | 22.51 | -8.53 | 13.99 | 1.81 | -0.11 | 1,769 |
| 20261221/06 | 32 | 67 | 17.69 | -15.30 | 2.39 | -6.14 | -2.62 | 2,149 |
| 20261221/07 | 29 | 81 | 17.96 | 29.96 | 47.92 | 38.69 | -1.97 | 2,114 |
| 20261221/08 | 27 | 43 | 13.87 | -64.35 | -50.49 | -58.10 | -1.85 | 2,300 |
| 20261221/09 | 28 | 26 | 16.14 | -5.52 | 10.63 | 2.44 | +0.08 | 2,384 |
| 20261221/10 | 20 | 2 | 1.15 | 11.58 | 12.73 | 12.12 | -1.00 | 2,400 |
| 20261221/10 | 37 | 40 | 25.51 | -2.76 | 22.75 | 11.28 | -0.96 | 2,510 |
| 20261221/11 | 22 | 21 | 12.89 | 20.18 | 33.07 | 26.46 | -2.19 | 2,550 |
| 20261221/12 | 27 | 42 | 15.44 | -4.16 | 11.29 | 4.88 | +0.12 | 2,547 |
| 20261221/13 | 29 | 102 | 15.60 | -6.19 | 9.40 | 1.44 | -0.59 | 2,714 |
| 20261221/14 | 28 | 52 | 19.25 | -19.56 | -0.30 | -10.85 | -0.58 | 2,852 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.06 | -14.74 | -10.68 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 5.54 | -16.00 | -10.46 |
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.50 | -16.27 | -8.77 |
| Will the highest temperature in Munich be 6°C on December 21? | 3.36 | -11.37 | -8.01 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 14.97 | 8.85 | 23.82 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 5.19 | 18.90 | 24.09 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 17.62 | 7.40 | 25.03 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 18.99 | 14.85 | 33.83 |
| Will Spider-Man die in Avengers: Doomsday? | 10.88 | 28.10 | 38.98 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 16.60 | 30.40 | 47.00 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |