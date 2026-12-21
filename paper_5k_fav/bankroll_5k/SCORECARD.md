# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $108.23 (pessimistic $45.98, optimistic $122.87).
- **Fill PnL** (marked to mid): $90.50 on 252 fills, $3,597 traded.
- **Net:** $198.73, pessimistic $136.48. That is about $786 per day (pessimistic $540).
- **Hours with a positive net:** 6 of 7.

- **Open inventory now:** $1,562.22 across 32 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-4.28, pessimistic $-66.53. Inventory at liquidation $1,359.21 against $1,562.22 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.97% (pessimistic +2.73%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $108.23 (pessimistic $45.98, optimistic $122.87).
- **Fill PnL** (marked to mid): $90.50 on 252 fills, $3,597 traded.
- **Net:** $198.73, pessimistic $136.48. That is about $786 per day (pessimistic $540).
- **Hours with a positive net:** 6 of 7.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 3.23 | -50.63 | -47.40 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.13 | -10.00 | -8.87 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 1.84 | -7.50 | -5.66 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.82 | -4.00 | -3.18 |
| Will MrBeast Gaming's next video get between 45 and 50 million views in week 1? | 4.57 | -6.81 | -2.24 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.16 | -1.89 | -1.73 |
| Will the highest temperature in Busan be 8°C on December 21? | 3.97 | -5.45 | -1.48 |
| Spread: Rams (-4.5) | 6.91 | 0.00 | 6.91 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 7.63 | 0.00 | 7.63 |
| Will the highest temperature in Seoul (Incheon) be 3°C on December 21? | 1.32 | 7.08 | 8.39 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 3.29 | 5.79 | 9.08 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 4.17 | 17.48 | 21.66 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 4.68 | 33.53 | 38.21 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 7.67 | 33.83 | 41.49 |
| Lions vs. Vikings: O/U 46.5 | 4.13 | 75.87 | 80.00 |