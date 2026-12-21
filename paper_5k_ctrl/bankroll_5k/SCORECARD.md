# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $230.32 (pessimistic $110.93, optimistic $268.22).
- **Fill PnL** (marked to mid): $105.36 on 454 fills, $6,856 traded.
- **Net:** $335.69, pessimistic $216.30. That is about $793 per day (pessimistic $511).
- **Hours with a positive net:** 11 of 12.

- **Open inventory now:** $2,113.53 across 41 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $173.69, pessimistic $54.30. Inventory at liquidation $1,951.53 against $2,113.53 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +6.71% (pessimistic +4.33%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 29 markets with about $2,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 12 (10.2 h of data).
- **Reward:** $230.32 (pessimistic $110.93, optimistic $268.22).
- **Fill PnL** (marked to mid): $105.36 on 454 fills, $6,856 traded.
- **Net:** $335.69, pessimistic $216.30. That is about $793 per day (pessimistic $511).
- **Hours with a positive net:** 11 of 12.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.90 | -16.00 | -15.10 |
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.45 | -10.70 | -9.24 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 7.50 | -16.27 | -8.77 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 2.31 | -7.97 | -5.66 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 2.56 | -7.50 | -4.94 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.65 | -6.09 | -3.44 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 22.14 | 0.00 | 22.14 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 12.26 | 18.33 | 30.58 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 15.82 | 17.01 | 32.83 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 9.19 | 29.20 | 38.39 |
| Will Spider-Man die in Avengers: Doomsday? | 9.09 | 30.60 | 39.69 |
| Will the highest temperature in Singapore be 32°C on December 21? | 2.27 | 45.66 | 47.93 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |