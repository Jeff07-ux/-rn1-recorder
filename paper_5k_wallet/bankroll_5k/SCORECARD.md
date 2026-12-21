# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $109.90 (pessimistic $53.95, optimistic $125.84).
- **Fill PnL** (marked to mid): $46.14 on 101 fills, $2,761 traded.
- **Net:** $156.04, pessimistic $100.08. That is about $917 per day (pessimistic $588).
- **Hours with a positive net:** 5 of 5.

- **Open inventory now:** $1,001.10 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $126.04, pessimistic $70.08. Inventory at liquidation $971.10 against $1,001.10 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +3.12% (pessimistic +2.00%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $109.90 (pessimistic $53.95, optimistic $125.84).
- **Fill PnL** (marked to mid): $46.14 on 101 fills, $2,761 traded.
- **Net:** $156.04, pessimistic $100.08. That is about $917 per day (pessimistic $588).
- **Hours with a positive net:** 5 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 14 | 29 | 23.86 | 2.27 | 26.13 | 10.75 | -1.07 | 383 |
| 20261220/23 | 12 | 8 | 15.36 | -1.60 | 13.76 | 8.52 | -3.81 | 417 |
| 20261220/23 | 18 | 12 | 34.02 | -5.02 | 29.00 | 15.42 | -4.76 | 565 |
| 20261221/00 | 14 | 23 | 21.47 | 52.08 | 73.56 | 60.41 | -0.47 | 593 |
| 20261221/01 | 21 | 29 | 15.20 | -1.60 | 13.60 | 4.98 | -0.12 | 1,001 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Jets vs. Cardinals | 0.00 | -11.87 | -11.87 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.79 | -13.74 | -9.94 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 1.44 | -2.03 | -0.59 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will there be 12 earthquakes of 5.5 or above magnitude worldwide? | 0.12 | 0.00 | 0.12 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.13 | 0.00 | 0.13 |
| Will the highest temperature in Wellington be 21°C on December 21? | 3.20 | -3.05 | 0.16 |
| Will MrBeast Gaming's next video get between 40 and 45 million views in week 1? | 0.19 | 0.00 | 0.19 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 3.31 | 0.99 | 4.30 |
| Jets vs. Cardinals: O/U 42.5 | 5.69 | 0.00 | 5.69 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.37 | 10.00 | 10.37 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 6.91 | 3.89 | 10.81 |
| Spread: Jets (-4.5) | 18.15 | 0.00 | 18.15 |
| Spread: Rams (-4.5) | 18.34 | 0.00 | 18.34 |
| Will Spider-Man die in Avengers: Doomsday? | 6.94 | 29.09 | 36.03 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 8.22 | 36.31 | 44.53 |