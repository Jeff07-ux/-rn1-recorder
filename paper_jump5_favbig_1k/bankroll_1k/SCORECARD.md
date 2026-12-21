# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $6.75 (pessimistic $2.72, optimistic $8.38).
- **Fill PnL** (marked to mid): $11.58 on 27 fills, $568 traded.
- **Net:** $18.33, pessimistic $14.30. That is about $440 per day (pessimistic $343).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $75.01 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $13.09, pessimistic $9.06. Inventory at liquidation $69.77 against $75.01 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +1.83% (pessimistic +1.43%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $6.75 (pessimistic $2.72, optimistic $8.38).
- **Fill PnL** (marked to mid): $11.58 on 27 fills, $568 traded.
- **Net:** $18.33, pessimistic $14.30. That is about $440 per day (pessimistic $343).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 10 | 27 | 6.75 | 11.58 | 18.33 | 14.30 | +0.65 | 75 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | -0.60 | -0.52 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.38 | 0.00 | 0.38 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.40 | 0.00 | 0.40 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.90 | 0.00 | 0.90 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.38 | 0.00 | 0.38 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.40 | 0.00 | 0.40 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.90 | 0.00 | 0.90 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.56 | 0.00 | 1.56 |
| Will Spider-Man die in Avengers: Doomsday? | 0.53 | 14.92 | 15.44 |