# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $14.44 (pessimistic $6.00, optimistic $16.93).
- **Fill PnL** (marked to mid): $-43.44 on 44 fills, $925 traded.
- **Net:** $-29.00, pessimistic $-37.44. That is about $-348 per day (pessimistic $-449).
- **Hours with a positive net:** 0 of 2.

- **Open inventory now:** $130.65 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-38.91, pessimistic $-47.35. Inventory at liquidation $120.74 against $130.65 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.90% (pessimistic -3.74%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $14.44 (pessimistic $6.00, optimistic $16.93).
- **Fill PnL** (marked to mid): $-43.44 on 44 fills, $925 traded.
- **Net:** $-29.00, pessimistic $-37.44. That is about $-348 per day (pessimistic $-449).
- **Hours with a positive net:** 0 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 16 | 8.30 | -17.05 | -8.75 | -13.55 | -1.16 | 157 |
| 20261221/01 | 9 | 28 | 6.14 | -26.39 | -20.25 | -23.89 | +0.56 | 131 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -24.62 | -22.21 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.44 | -8.10 | -7.66 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.04 | 0.00 | 0.04 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.25 | 0.00 | 0.25 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.38 | 0.00 | 0.38 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.40 | 0.00 | 0.40 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.38 | 0.00 | 0.38 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.40 | 0.00 | 0.40 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.99 | 0.00 | 1.99 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.53 | 0.51 | 2.05 |