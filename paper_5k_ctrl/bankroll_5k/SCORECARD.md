# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 3 (2.1 h of data).
- **Reward:** $79.95 (pessimistic $43.26, optimistic $95.47).
- **Fill PnL** (marked to mid): $-3.12 on 56 fills, $1,719 traded.
- **Net:** $76.84, pessimistic $40.14. That is about $885 per day (pessimistic $462).
- **Hours with a positive net:** 3 of 3.

- **Open inventory now:** $582.83 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $56.42, pessimistic $19.72. Inventory at liquidation $562.41 against $582.83 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.54% (pessimistic +0.80%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $4,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (2.1 h of data).
- **Reward:** $79.95 (pessimistic $43.26, optimistic $95.47).
- **Fill PnL** (marked to mid): $-3.12 on 56 fills, $1,719 traded.
- **Net:** $76.84, pessimistic $40.14. That is about $885 per day (pessimistic $462).
- **Hours with a positive net:** 3 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 30 | 26.53 | 1.56 | 28.08 | 10.93 | -1.08 | 377 |
| 20261220/23 | 12 | 8 | 15.39 | -1.60 | 13.80 | 8.54 | -3.81 | 411 |
| 20261220/23 | 18 | 18 | 38.04 | -3.08 | 34.96 | 20.67 | -4.35 | 583 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.60 | -10.60 | -9.00 |
| Will Spider-Man die in Avengers: Doomsday? | 5.24 | -6.03 | -0.80 |
| Will the highest temperature in Wellington be 21°C on December 21? | 1.55 | -2.33 | -0.78 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.02 | 0.00 | 0.02 |
| Will there be 12 earthquakes of 5.5 or above magnitude worldwide? | 0.12 | 0.00 | 0.12 |
| Will the highest temperature in Houston be between 60°F and 61°F on December 20? | 0.12 | 0.00 | 0.12 |
| Will the highest temperature in Warsaw be 10°C on December 21? | 0.30 | -0.02 | 0.29 |
| Spread: Broncos (-7.5) | 2.24 | 0.00 | 2.24 |
| Will the highest temperature in Los Angeles be between 72°F and 73°F on December | 0.81 | 1.65 | 2.46 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 360m and 400m? | 4.98 | -1.40 | 3.58 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 5.37 | 0.00 | 5.37 |
| Jets vs. Cardinals: O/U 42.5 | 5.69 | 0.00 | 5.69 |
| Spread: Rams (-4.5) | 15.05 | 0.00 | 15.05 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 5.14 | 29.00 | 34.14 |