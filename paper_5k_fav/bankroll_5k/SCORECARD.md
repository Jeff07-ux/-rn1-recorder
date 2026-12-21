# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $69.75 (pessimistic $28.49, optimistic $77.14).
- **Fill PnL** (marked to mid): $80.71 on 125 fills, $2,297 traded.
- **Net:** $150.47, pessimistic $109.21. That is about $902 per day (pessimistic $655).
- **Hours with a positive net:** 3 of 4.

- **Open inventory now:** $1,223.64 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $86.16, pessimistic $44.90. Inventory at liquidation $1,159.33 against $1,223.64 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.01% (pessimistic +2.18%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 29 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $69.75 (pessimistic $28.49, optimistic $77.14).
- **Fill PnL** (marked to mid): $80.71 on 125 fills, $2,297 traded.
- **Net:** $150.47, pessimistic $109.21. That is about $902 per day (pessimistic $655).
- **Hours with a positive net:** 3 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 21.67 | 7.53 | 29.20 | 15.96 | -0.43 | 216 |
| 20261221/01 | 23 | 38 | 16.38 | -15.90 | 0.48 | -8.60 | +0.19 | 579 |
| 20261221/02 | 30 | 29 | 14.79 | -22.40 | -7.61 | -16.26 | -2.19 | 807 |
| 20261221/03 | 29 | 34 | 16.91 | 111.48 | 128.39 | 118.11 | -3.74 | 1,224 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 0.83 | -7.50 | -6.67 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.75 | -6.61 | -3.86 |
| Will MrBeast's next video get between 70 and 80 million views on week 1? | 0.60 | -3.50 | -2.90 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.36 | -1.20 | -0.84 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.51 | -1.33 | -0.82 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 4.58 | 0.00 | 4.58 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 2.19 | 3.90 | 6.09 |
| Spread: Rams (-4.5) | 6.91 | 0.00 | 6.91 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 1.84 | 8.44 | 10.28 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 5.85 | 4.83 | 10.68 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.71 | 22.79 | 23.50 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 3.01 | 21.08 | 24.09 |
| Lions vs. Vikings: O/U 46.5 | 3.50 | 47.95 | 51.45 |