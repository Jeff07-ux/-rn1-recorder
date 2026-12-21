# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $102.03 (pessimistic $51.84, optimistic $116.72).
- **Fill PnL** (marked to mid): $52.45 on 80 fills, $2,128 traded.
- **Net:** $154.48, pessimistic $104.29. That is about $1,202 per day (pessimistic $811).
- **Hours with a positive net:** 4 of 4.

- **Open inventory now:** $627.49 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $131.75, pessimistic $81.56. Inventory at liquidation $604.76 against $627.49 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.09% (pessimistic +2.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $102.03 (pessimistic $51.84, optimistic $116.72).
- **Fill PnL** (marked to mid): $52.45 on 80 fills, $2,128 traded.
- **Net:** $154.48, pessimistic $104.29. That is about $1,202 per day (pessimistic $811).
- **Hours with a positive net:** 4 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 30 | 26.53 | 1.56 | 28.08 | 10.93 | -1.08 | 377 |
| 20261220/23 | 12 | 8 | 15.39 | -1.60 | 13.80 | 8.54 | -3.81 | 411 |
| 20261220/23 | 18 | 18 | 38.04 | -3.08 | 34.96 | 20.67 | -4.35 | 583 |
| 20261221/00 | 14 | 24 | 22.07 | 55.57 | 77.64 | 64.15 | -0.43 | 627 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.07 | -5.60 | -2.53 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 0.65 | -0.55 | 0.10 |
| Will there be 12 earthquakes of 5.5 or above magnitude worldwide? | 0.12 | 0.00 | 0.12 |
| Will the highest temperature in Houston be between 60°F and 61°F on December 20? | 0.12 | 0.00 | 0.12 |
| Will the highest temperature in Warsaw be 10°C on December 21? | 0.30 | -0.02 | 0.29 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.39 | -0.03 | 0.35 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 4.98 | -1.40 | 3.58 |
| Jets vs. Cardinals: O/U 42.5 | 5.69 | 0.00 | 5.69 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 2.73 | 3.74 | 6.47 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 6.91 | 1.25 | 8.16 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 22.14 | 0.00 | 22.14 |
| Will Spider-Man die in Avengers: Doomsday? | 6.56 | 27.83 | 34.39 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 6.40 | 42.92 | 49.32 |