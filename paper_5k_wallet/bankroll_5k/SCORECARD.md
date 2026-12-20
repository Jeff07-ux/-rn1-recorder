# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $23.86 (pessimistic $8.48, optimistic $25.01).
- **Fill PnL** (marked to mid): $2.27 on 29 fills, $1,481 traded.
- **Net:** $26.13, pessimistic $10.75. That is about $627 per day (pessimistic $258).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $383.00 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $19.15, pessimistic $3.77. Inventory at liquidation $376.02 against $383.00 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.52% (pessimistic +0.22%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $3,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $23.86 (pessimistic $8.48, optimistic $25.01).
- **Fill PnL** (marked to mid): $2.27 on 29 fills, $1,481 traded.
- **Net:** $26.13, pessimistic $10.75. That is about $627 per day (pessimistic $258).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 29 | 23.86 | 2.27 | 26.13 | 10.75 | -1.07 | 383 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Jets vs. Cardinals | 0.00 | -11.87 | -11.87 |
| Will Spider-Man die in Avengers: Doomsday? | 1.89 | -4.94 | -3.05 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.02 | 0.00 | 0.02 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.43 | 0.00 | 0.43 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 0.62 | 0.00 | 0.62 |
| Anthropic announces its own chip before 2028? | 0.69 | 0.00 | 0.69 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 0.83 | 0.00 | 0.83 |
| Will the highest temperature in Wellington be 21°C on December 21? | 0.00 | 1.52 | 1.52 |
| Anthropic announces its own chip before 2028? | 0.69 | 0.00 | 0.69 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 0.83 | 0.00 | 0.83 |
| Will the highest temperature in Wellington be 21°C on December 21? | 0.00 | 1.52 | 1.52 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 2.34 | 0.00 | 2.34 |
| Will the highest temperature in Los Angeles be between 72°F and 73°F on December | 0.81 | 1.65 | 2.46 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 4.98 | -1.40 | 3.58 |
| Spread: Jets (-4.5) | 9.48 | 0.00 | 9.48 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 1.77 | 17.32 | 19.08 |