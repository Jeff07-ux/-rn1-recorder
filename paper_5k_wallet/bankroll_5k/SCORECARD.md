# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $94.71 (pessimistic $47.37, optimistic $107.63).
- **Fill PnL** (marked to mid): $47.73 on 72 fills, $2,092 traded.
- **Net:** $142.44, pessimistic $95.10. That is about $1,108 per day (pessimistic $740).
- **Hours with a positive net:** 4 of 4.

- **Open inventory now:** $593.18 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $123.05, pessimistic $75.71. Inventory at liquidation $573.79 against $593.18 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +2.85% (pessimistic +1.90%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $94.71 (pessimistic $47.37, optimistic $107.63).
- **Fill PnL** (marked to mid): $47.73 on 72 fills, $2,092 traded.
- **Net:** $142.44, pessimistic $95.10. That is about $1,108 per day (pessimistic $740).
- **Hours with a positive net:** 4 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 29 | 23.86 | 2.27 | 26.13 | 10.75 | -1.07 | 383 |
| 20261220/23 | 12 | 8 | 15.36 | -1.60 | 13.76 | 8.52 | -3.81 | 417 |
| 20261220/23 | 18 | 12 | 34.02 | -5.02 | 29.00 | 15.42 | -4.76 | 565 |
| 20261221/00 | 14 | 23 | 21.47 | 52.08 | 73.56 | 60.41 | -0.47 | 593 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Jets vs. Cardinals | 0.00 | -11.87 | -11.87 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.88 | -11.00 | -8.12 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 0.65 | -0.55 | 0.10 |
| Will there be 12 earthquakes of 5.5 or above magnitude worldwide? | 0.12 | 0.00 | 0.12 |
| Will the highest temperature in Houston be between 60°F and 61°F on December 20? | 0.12 | 0.00 | 0.12 |
| Will the highest temperature in Wellington be 21°C on December 21? | 3.20 | -3.05 | 0.16 |
| Will the highest temperature in Warsaw be 10°C on December 21? | 0.30 | -0.02 | 0.29 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.34 | 0.00 | 0.34 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 4.98 | -1.40 | 3.58 |
| Jets vs. Cardinals: O/U 42.5 | 5.69 | 0.00 | 5.69 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 2.73 | 3.74 | 6.47 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 6.91 | 1.25 | 8.16 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 18.34 | 0.00 | 18.34 |
| Will Spider-Man die in Avengers: Doomsday? | 6.38 | 27.31 | 33.69 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 6.22 | 42.92 | 49.14 |