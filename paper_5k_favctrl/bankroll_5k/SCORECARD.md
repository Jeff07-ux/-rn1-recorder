# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $39.91 (pessimistic $16.54, optimistic $43.00).
- **Fill PnL** (marked to mid): $-9.37 on 63 fills, $1,235 traded.
- **Net:** $30.54, pessimistic $7.17. That is about $366 per day (pessimistic $86).
- **Hours with a positive net:** 2 of 2.

- **Open inventory now:** $578.85 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $6.34, pessimistic $-17.03. Inventory at liquidation $554.65 against $578.85 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.61% (pessimistic +0.14%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $39.91 (pessimistic $16.54, optimistic $43.00).
- **Fill PnL** (marked to mid): $-9.37 on 63 fills, $1,235 traded.
- **Net:** $30.54, pessimistic $7.17. That is about $366 per day (pessimistic $86).
- **Hours with a positive net:** 2 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 22.55 | 7.53 | 30.08 | 16.36 | -0.43 | 216 |
| 20261221/01 | 23 | 39 | 17.36 | -16.90 | 0.46 | -9.19 | +0.12 | 579 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will Spider-Man die in Avengers: Doomsday? | 1.91 | -8.19 | -6.28 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 1.44 | -2.03 | -0.59 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 2.02 | -2.00 | 0.02 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.13 | 0.00 | 0.13 |
| Will MrBeast Gaming's next video get between 40 and 45 million views in week 1? | 0.19 | 0.00 | 0.19 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.94 | -0.68 | 0.26 |
| Will the highest temperature in Wellington be 21°C on December 21? | 1.89 | 0.00 | 1.89 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.98 | 0.00 | 1.98 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.99 | 0.00 | 1.99 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 3.58 | 0.29 | 3.87 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 1.54 | 3.89 | 5.44 |
| Spread: Rams (-4.5) | 7.09 | 0.00 | 7.09 |
| Will Elon Musk post 65-89 tweets from December 19 to December 21, 2026? | 0.37 | 10.00 | 10.37 |