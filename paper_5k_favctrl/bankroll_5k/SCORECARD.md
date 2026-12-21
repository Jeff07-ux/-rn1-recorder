# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $56.66 (pessimistic $23.57, optimistic $63.63).
- **Fill PnL** (marked to mid): $-31.77 on 92 fills, $1,768 traded.
- **Net:** $24.88, pessimistic $-8.20. That is about $199 per day (pessimistic $-66).
- **Hours with a positive net:** 2 of 3.

- **Open inventory now:** $807.31 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-71.66, pessimistic $-104.74. Inventory at liquidation $710.77 against $807.31 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.50% (pessimistic -0.16%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 30 markets with about $3,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $56.66 (pessimistic $23.57, optimistic $63.63).
- **Fill PnL** (marked to mid): $-31.77 on 92 fills, $1,768 traded.
- **Net:** $24.88, pessimistic $-8.20. That is about $199 per day (pessimistic $-66).
- **Hours with a positive net:** 2 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 22.55 | 7.53 | 30.08 | 16.36 | -0.43 | 216 |
| 20261221/01 | 23 | 39 | 17.36 | -16.90 | 0.46 | -9.19 | +0.12 | 579 |
| 20261221/02 | 30 | 29 | 16.75 | -22.40 | -5.66 | -15.37 | -2.19 | 807 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 3.03 | -16.21 | -13.18 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 2.09 | -10.52 | -8.43 |
| Will NVIDIA close above its Jensen-return close by February 26, 2027? | 0.49 | -6.00 | -5.51 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.23 | -0.82 | -0.59 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will the highest temperature in Tokyo be 5°C on December 21? | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the highest temperature in Houston be between 60°F and 61°F on December 20? | 2.73 | -0.21 | 2.52 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 2.16 | 0.54 | 2.71 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 2.80 | 0.00 | 2.80 |
| Will Spider-Man die in Avengers: Doomsday? | 2.21 | 1.42 | 3.63 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 5.25 | -1.08 | 4.17 |
| Spread: Rams (-4.5) | 7.09 | 0.00 | 7.09 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.59 | 13.56 | 14.15 |