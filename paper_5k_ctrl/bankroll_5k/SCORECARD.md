# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 15 (12.3 h of data).
- **Reward:** $261.48 (pessimistic $125.69, optimistic $307.79).
- **Fill PnL** (marked to mid): $47.08 on 525 fills, $7,648 traded.
- **Net:** $308.55, pessimistic $172.76. That is about $602 per day (pessimistic $337).
- **Hours with a positive net:** 13 of 15.

- **Open inventory now:** $2,400.36 across 49 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $201.92, pessimistic $66.13. Inventory at liquidation $2,293.73 against $2,400.36 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +6.17% (pessimistic +3.46%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 15 (12.3 h of data).
- **Reward:** $261.48 (pessimistic $125.69, optimistic $307.79).
- **Fill PnL** (marked to mid): $47.08 on 525 fills, $7,648 traded.
- **Net:** $308.55, pessimistic $172.76. That is about $602 per day (pessimistic $337).
- **Hours with a positive net:** 13 of 15.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.63 | -57.01 | -56.38 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.60 | -20.72 | -17.12 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 3.59 | -16.00 | -12.41 |
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.50 | -16.27 | -8.77 |
| Will the highest temperature in Hong Kong be 15°C on December 21? | 3.28 | -7.63 | -4.35 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 22.14 | 0.00 | 22.14 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 17.06 | 11.04 | 28.10 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 11.20 | 21.97 | 33.17 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 14.85 | 23.53 | 38.38 |
| Will Spider-Man die in Avengers: Doomsday? | 9.56 | 31.59 | 41.16 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.69 | 54.71 | 57.39 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |