# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy (frozen): `paper_rw_1back_jump`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $21.67 (pessimistic $8.43, optimistic $21.00).
- **Fill PnL** (marked to mid): $7.53 on 24 fills, $409 traded.
- **Net:** $29.20, pessimistic $15.96. That is about $700 per day (pessimistic $383).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $216.19 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $11.81, pessimistic $-1.43. Inventory at liquidation $198.80 against $216.19 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.58% (pessimistic +0.32%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $2,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $21.67 (pessimistic $8.43, optimistic $21.00).
- **Fill PnL** (marked to mid): $7.53 on 24 fills, $409 traded.
- **Net:** $29.20, pessimistic $15.96. That is about $700 per day (pessimistic $383).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 15 | 24 | 21.67 | 7.53 | 29.20 | 15.96 | -0.43 | 216 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.47 | -3.00 | -1.53 |
| Will "Avengers: Doomsday" score at least 41 on the Rotten Tomatoes Tomatometer? | 1.05 | -1.05 | -0.00 |
| Will Donald Trump post 60-79 Truth Social posts from December 15 to December 22, | 0.65 | -0.55 | 0.10 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.25 | 0.00 | 0.25 |
| Will "Godzilla x Kong: Supernova" Opening Weekend Box Office be between 50m and  | 0.32 | 0.00 | 0.32 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.39 | -0.03 | 0.35 |
| Will the highest temperature in Houston be between 62°F and 63°F on December 20? | 0.68 | 0.00 | 0.68 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.09 | 0.00 | 1.09 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.21 | 0.00 | 1.21 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 355m and 365m? | 1.91 | -0.50 | 1.41 |
| Will the highest temperature in Wellington be 21°C on December 21? | 1.89 | 0.00 | 1.89 |
| Will "Avengers: Doomsday" Opening Weekend Box Office be between 365m and 375m? | 1.51 | 1.25 | 2.76 |
| Spread: Rams (-4.5) | 6.91 | 0.00 | 6.91 |
| Will Spider-Man die in Avengers: Doomsday? | 1.32 | 11.41 | 12.73 |