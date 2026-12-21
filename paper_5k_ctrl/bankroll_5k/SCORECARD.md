# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 10 (8.2 h of data).
- **Reward:** $194.67 (pessimistic $93.04, optimistic $224.37).
- **Fill PnL** (marked to mid): $90.71 on 306 fills, $5,234 traded.
- **Net:** $285.38, pessimistic $183.74. That is about $840 per day (pessimistic $541).
- **Hours with a positive net:** 9 of 10.

- **Open inventory now:** $1,768.80 across 36 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $85.68, pessimistic $-15.96. Inventory at liquidation $1,569.10 against $1,768.80 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +5.71% (pessimistic +3.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $3,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 10 (8.2 h of data).
- **Reward:** $194.67 (pessimistic $93.04, optimistic $224.37).
- **Fill PnL** (marked to mid): $90.71 on 306 fills, $5,234 traded.
- **Net:** $285.38, pessimistic $183.74. That is about $840 per day (pessimistic $541).
- **Hours with a positive net:** 9 of 10.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.20 | -10.00 | -8.80 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 1.84 | -7.50 | -5.66 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 1.44 | -5.46 | -4.02 |
| Will the highest temperature in Wellington be 21°C on December 21? | 3.91 | -6.70 | -2.78 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 4.60 | -6.81 | -2.21 |
| Will the highest temperature in Busan be 8°C on December 21? | 3.97 | -6.13 | -2.16 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 3.29 | 5.79 | 9.08 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 22.14 | 0.00 | 22.14 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 9.60 | 17.48 | 27.08 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 13.70 | 18.36 | 32.05 |
| Will Spider-Man die in Avengers: Doomsday? | 8.31 | 29.61 | 37.92 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 7.11 | 35.48 | 42.58 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |