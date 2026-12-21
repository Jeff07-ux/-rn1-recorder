# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $38.05 (pessimistic $15.73, optimistic $40.80).
- **Fill PnL** (marked to mid): $-8.37 on 62 fills, $1,234 traded.
- **Net:** $29.68, pessimistic $7.36. That is about $356 per day (pessimistic $88).
- **Hours with a positive net:** 2 of 2.

- **Open inventory now:** $578.85 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $5.48, pessimistic $-16.84. Inventory at liquidation $554.65 against $578.85 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.59% (pessimistic +0.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $38.05 (pessimistic $15.73, optimistic $40.80).
- **Fill PnL** (marked to mid): $-8.37 on 62 fills, $1,234 traded.
- **Net:** $29.68, pessimistic $7.36. That is about $356 per day (pessimistic $88).
- **Hours with a positive net:** 2 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 21.67 | 7.53 | 29.20 | 15.96 | -0.43 | 216 |
| 20261221/01 | 23 | 38 | 16.38 | -15.90 | 0.48 | -8.60 | +0.19 | 579 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will Spider-Man die in Avengers: Doomsday? | 1.84 | -7.19 | -5.35 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 1.44 | -2.03 | -0.59 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | -0.60 | -0.52 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 1.91 | -2.00 | -0.09 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.83 | -0.68 | 0.15 |
| Will MrBeast Gaming's next video get between 40 and 45 million views in week 1? | 0.19 | 0.00 | 0.19 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 1.26 | 0.60 | 1.86 |
| Will the highest temperature in Wellington be 21°C on December 21? | 1.89 | 0.00 | 1.89 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.99 | 0.00 | 1.99 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 3.19 | 0.29 | 3.48 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 1.51 | 3.89 | 5.41 |
| Spread: Rams (-4.5) | 6.91 | 0.00 | 6.91 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.36 | 10.00 | 10.36 |