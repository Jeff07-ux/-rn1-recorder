# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $15.55 (pessimistic $6.46, optimistic $18.23).
- **Fill PnL** (marked to mid): $-44.63 on 46 fills, $934 traded.
- **Net:** $-29.08, pessimistic $-38.17. That is about $-349 per day (pessimistic $-458).
- **Hours with a positive net:** 0 of 2.

- **Open inventory now:** $138.71 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-40.50, pessimistic $-49.59. Inventory at liquidation $127.29 against $138.71 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.91% (pessimistic -3.82%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $15.55 (pessimistic $6.46, optimistic $18.23).
- **Fill PnL** (marked to mid): $-44.63 on 46 fills, $934 traded.
- **Net:** $-29.08, pessimistic $-38.17. That is about $-349 per day (pessimistic $-458).
- **Hours with a positive net:** 0 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 17 | 8.69 | -16.75 | -8.05 | -13.06 | -1.10 | 160 |
| 20261221/01 | 9 | 29 | 6.85 | -27.88 | -21.03 | -25.11 | +0.35 | 139 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.60 | -26.94 | -24.34 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.71 | -6.96 | -6.24 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.05 | 0.00 | 0.05 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.38 | 0.00 | 0.38 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.86 | 0.00 | 0.86 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.38 | 0.00 | 0.38 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.86 | 0.00 | 0.86 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.99 | 0.00 | 1.99 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.53 | 0.51 | 2.05 |