# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 11 (9.2 h of data).
- **Reward:** $212.36 (pessimistic $102.20, optimistic $245.38).
- **Fill PnL** (marked to mid): $75.40 on 373 fills, $6,046 traded.
- **Net:** $287.76, pessimistic $177.60. That is about $754 per day (pessimistic $466).
- **Hours with a positive net:** 10 of 11.

- **Open inventory now:** $2,149.44 across 39 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $128.58, pessimistic $18.42. Inventory at liquidation $1,990.26 against $2,149.44 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +5.76% (pessimistic +3.55%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 32 markets with about $3,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 11 (9.2 h of data).
- **Reward:** $212.36 (pessimistic $102.20, optimistic $245.38).
- **Fill PnL** (marked to mid): $75.40 on 373 fills, $6,046 traded.
- **Net:** $287.76, pessimistic $177.60. That is about $754 per day (pessimistic $466).
- **Hours with a positive net:** 10 of 11.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 1.34 | -28.86 | -27.51 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.64 | -13.38 | -12.74 |
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 2.31 | -7.97 | -5.66 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 2.20 | -7.50 | -5.30 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.25 | -4.89 | -4.63 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 22.14 | 0.00 | 22.14 |
| Will the highest temperature in Singapore be 32°C on December 21? | 1.87 | 29.28 | 31.16 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 14.57 | 18.17 | 32.74 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 10.81 | 23.60 | 34.41 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 7.78 | 31.29 | 39.07 |
| Will Spider-Man die in Avengers: Doomsday? | 8.65 | 33.57 | 42.23 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |