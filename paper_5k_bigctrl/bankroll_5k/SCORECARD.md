# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $17.40 (pessimistic $7.72, optimistic $20.96).
- **Fill PnL** (marked to mid): $8.06 on 40 fills, $847 traded.
- **Net:** $25.46, pessimistic $15.79. That is about $610 per day (pessimistic $379).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $441.13 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $10.27, pessimistic $0.60. Inventory at liquidation $425.94 against $441.13 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.51% (pessimistic +0.32%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $17.40 (pessimistic $7.72, optimistic $20.96).
- **Fill PnL** (marked to mid): $8.06 on 40 fills, $847 traded.
- **Net:** $25.46, pessimistic $15.79. That is about $610 per day (pessimistic $379).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 23 | 40 | 17.40 | 8.06 | 25.46 | 15.79 | +0.11 | 441 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will Spider-Man die in Avengers: Doomsday? | 0.63 | -2.23 | -1.59 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 0.00 | 0.00 | 0.00 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.13 | 0.00 | 0.13 |
| Will MrBeast Gaming's next video get between 40 and 45 million views in week 1? | 0.19 | 0.00 | 0.19 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.94 | -0.68 | 0.26 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.38 | 0.00 | 0.38 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 0.58 | 0.60 | 1.18 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.72 | 0.56 | 1.28 |
| Will "Last Christmas - Wham!" be the #1 song this week? | 1.38 | 0.00 | 1.38 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.54 | 0.00 | 1.54 |
| Will the highest temperature in Houston be between 60°F and 61°F on December 20? | 1.67 | 0.11 | 1.78 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 2.32 | 0.00 | 2.32 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 0.00 | 3.15 | 3.15 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.37 | 10.00 | 10.37 |