# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $118.45 (pessimistic $59.13, optimistic $136.44).
- **Fill PnL** (marked to mid): $47.36 on 119 fills, $2,965 traded.
- **Net:** $165.81, pessimistic $106.49. That is about $974 per day (pessimistic $625).
- **Hours with a positive net:** 5 of 5.

- **Open inventory now:** $928.38 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $136.53, pessimistic $77.21. Inventory at liquidation $899.10 against $928.38 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.32% (pessimistic +2.13%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 22 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $118.45 (pessimistic $59.13, optimistic $136.44).
- **Fill PnL** (marked to mid): $47.36 on 119 fills, $2,965 traded.
- **Net:** $165.81, pessimistic $106.49. That is about $974 per day (pessimistic $625).
- **Hours with a positive net:** 5 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 30 | 26.53 | 1.56 | 28.08 | 10.93 | -1.08 | 377 |
| 20261220/23 | 12 | 8 | 15.39 | -1.60 | 13.80 | 8.54 | -3.81 | 411 |
| 20261220/23 | 18 | 18 | 38.04 | -3.08 | 34.96 | 20.67 | -4.35 | 583 |
| 20261221/00 | 14 | 24 | 22.07 | 55.57 | 77.64 | 64.15 | -0.43 | 627 |
| 20261221/01 | 22 | 39 | 16.42 | -5.09 | 11.33 | 2.20 | +0.16 | 928 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Jets vs. Cardinals | 2.53 | -12.59 | -10.06 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.14 | -5.04 | -0.90 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 1.44 | -2.03 | -0.59 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will there be 12 earthquakes of 5.5 or above magnitude worldwide? | 0.12 | 0.00 | 0.12 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.13 | 0.00 | 0.13 |
| Will MrBeast Gaming's next video get between 40 and 45 million views in week 1? | 0.19 | 0.00 | 0.19 |
| Will the highest temperature in Warsaw be 10°C on December 21? | 0.30 | -0.02 | 0.29 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 3.31 | 0.99 | 4.30 |
| Jets vs. Cardinals: O/U 42.5 | 5.69 | 0.00 | 5.69 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.37 | 10.00 | 10.37 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 6.91 | 3.89 | 10.81 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 22.14 | 0.00 | 22.14 |
| Will Spider-Man die in Avengers: Doomsday? | 7.15 | 22.30 | 29.45 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 8.72 | 36.31 | 45.03 |