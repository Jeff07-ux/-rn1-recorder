# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $93.40 (pessimistic $41.84, optimistic $111.06).
- **Fill PnL** (marked to mid): $35.84 on 223 fills, $3,035 traded.
- **Net:** $129.24, pessimistic $77.68. That is about $612 per day (pessimistic $368).
- **Hours with a positive net:** 5 of 6.

- **Open inventory now:** $1,413.92 across 32 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-73.14, pessimistic $-124.70. Inventory at liquidation $1,211.54 against $1,413.92 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.58% (pessimistic +1.55%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $93.40 (pessimistic $41.84, optimistic $111.06).
- **Fill PnL** (marked to mid): $35.84 on 223 fills, $3,035 traded.
- **Net:** $129.24, pessimistic $77.68. That is about $612 per day (pessimistic $368).
- **Hours with a positive net:** 5 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 23 | 40 | 17.40 | 8.06 | 25.46 | 15.79 | +0.11 | 441 |
| 20261221/02 | 30 | 22 | 15.94 | -14.02 | 1.91 | -7.37 | -2.93 | 661 |
| 20261221/03 | 27 | 33 | 18.99 | 66.19 | 85.18 | 74.53 | -4.08 | 1,027 |
| 20261221/04 | 33 | 23 | 12.21 | -16.31 | -4.10 | -10.80 | -1.69 | 989 |
| 20261221/04 | 38 | 39 | 6.20 | -4.79 | 1.41 | -1.64 | -2.44 | 1,166 |
| 20261221/05 | 38 | 66 | 22.67 | -3.29 | 19.38 | 7.17 | -0.20 | 1,414 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -72.64 | -69.89 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.20 | -10.00 | -8.80 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 1.84 | -7.50 | -5.66 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 1.44 | -5.46 | -4.02 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 4.60 | -6.81 | -2.21 |
| Will the highest temperature in Busan be 8°C on December 21? | 3.97 | -6.13 | -2.16 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.19 | -1.89 | -1.69 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will the highest temperature in Chengdu be 9°C on December 21? | 0.86 | 5.15 | 6.01 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 7.63 | 0.00 | 7.63 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 2.91 | 5.80 | 8.71 |
| Will the highest temperature in Seoul (Incheon) be 3°C on December 21? | 1.41 | 7.34 | 8.75 |
| Will Spider-Man die in Avengers: Doomsday? | 1.79 | 7.17 | 8.96 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 2.69 | 13.87 | 16.55 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 7.29 | 24.89 | 32.18 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |