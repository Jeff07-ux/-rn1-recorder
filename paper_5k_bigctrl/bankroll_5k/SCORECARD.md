# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $52.32 (pessimistic $22.71, optimistic $61.63).
- **Fill PnL** (marked to mid): $60.23 on 95 fills, $1,734 traded.
- **Net:** $112.55, pessimistic $82.95. That is about $900 per day (pessimistic $663).
- **Hours with a positive net:** 3 of 3.

- **Open inventory now:** $1,027.07 across 21 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $54.39, pessimistic $24.79. Inventory at liquidation $968.91 against $1,027.07 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.25% (pessimistic +1.66%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 27 markets with about $3,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $52.32 (pessimistic $22.71, optimistic $61.63).
- **Fill PnL** (marked to mid): $60.23 on 95 fills, $1,734 traded.
- **Net:** $112.55, pessimistic $82.95. That is about $900 per day (pessimistic $663).
- **Hours with a positive net:** 3 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 23 | 40 | 17.40 | 8.06 | 25.46 | 15.79 | +0.11 | 441 |
| 20261221/02 | 30 | 22 | 15.94 | -14.02 | 1.91 | -7.37 | -2.93 | 661 |
| 20261221/03 | 27 | 33 | 18.99 | 66.19 | 85.18 | 74.53 | -4.08 | 1,027 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.11 | -11.84 | -9.73 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 0.83 | -7.50 | -6.67 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 1.74 | -3.50 | -1.76 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.42 | -1.20 | -0.78 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.75 | -1.33 | -0.58 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 0.00 | 0.00 | 0.00 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.03 | 0.00 | 0.03 |
| Will the highest temperature in Busan be 8°C on December 21? | 2.17 | 1.62 | 3.79 |
| Will the highest temperature in Houston be between 60°F and 61°F on December 20? | 4.70 | -0.22 | 4.48 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 4.58 | 0.00 | 4.58 |
| Will Spider-Man die in Avengers: Doomsday? | 1.22 | 3.82 | 5.04 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.80 | 3.97 | 5.77 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 0.32 | 7.19 | 7.52 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.72 | 22.79 | 23.51 |
| Lions vs. Vikings: O/U 46.5 | 3.50 | 47.95 | 51.45 |