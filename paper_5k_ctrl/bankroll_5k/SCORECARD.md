# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 9 (7.2 h of data).
- **Reward:** $172.16 (pessimistic $82.70, optimistic $198.22).
- **Fill PnL** (marked to mid): $99.23 on 238 fills, $4,454 traded.
- **Net:** $271.39, pessimistic $181.93. That is about $910 per day (pessimistic $610).
- **Hours with a positive net:** 8 of 9.

- **Open inventory now:** $1,401.12 across 32 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $200.57, pessimistic $111.11. Inventory at liquidation $1,330.30 against $1,401.12 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +5.43% (pessimistic +3.64%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 35 markets with about $3,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (7.2 h of data).
- **Reward:** $172.16 (pessimistic $82.70, optimistic $198.22).
- **Fill PnL** (marked to mid): $99.23 on 238 fills, $4,454 traded.
- **Net:** $271.39, pessimistic $181.93. That is about $910 per day (pessimistic $610).
- **Hours with a positive net:** 8 of 9.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.39 | -49.54 | -46.14 |
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 1.31 | -7.50 | -6.19 |
| Will the highest temperature in Busan be 8°C on December 21? | 2.92 | -6.23 | -3.31 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.80 | -4.00 | -3.20 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.00 | -2.46 | -2.46 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.19 | -1.89 | -1.69 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.14 | -5.04 | -0.90 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.90 | 16.63 | 17.53 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 8.27 | 11.09 | 19.36 |
| Spread: Rams (-4.5) | 22.14 | 0.00 | 22.14 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 13.07 | 18.69 | 31.76 |
| Will Spider-Man die in Avengers: Doomsday? | 7.95 | 30.02 | 37.96 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 5.91 | 32.34 | 38.25 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |