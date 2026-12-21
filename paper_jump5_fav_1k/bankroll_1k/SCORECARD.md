# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $8.30 (pessimistic $3.50, optimistic $9.51).
- **Fill PnL** (marked to mid): $-17.05 on 16 fills, $374 traded.
- **Net:** $-8.75, pessimistic $-13.55. That is about $-210 per day (pessimistic $-325).
- **Hours with a positive net:** 0 of 1.

- **Open inventory now:** $156.54 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-27.20, pessimistic $-32.00. Inventory at liquidation $138.09 against $156.54 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.87% (pessimistic -1.36%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $8.30 (pessimistic $3.50, optimistic $9.51).
- **Fill PnL** (marked to mid): $-17.05 on 16 fills, $374 traded.
- **Net:** $-8.75, pessimistic $-13.55. That is about $-210 per day (pessimistic $-325).
- **Hours with a positive net:** 0 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 16 | 8.30 | -17.05 | -8.75 | -13.55 | -1.16 | 157 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.36 | -13.00 | -12.64 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.54 | -3.00 | -1.46 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.04 | 0.00 | 0.04 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.25 | 0.00 | 0.25 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.38 | 0.00 | 0.38 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.52 | -0.03 | 0.49 |
| Will Spider-Man die in Avengers: Doomsday? | 1.88 | -1.02 | 0.87 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.04 | 0.00 | 0.04 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.25 | 0.00 | 0.25 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.38 | 0.00 | 0.38 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.52 | -0.03 | 0.49 |
| Will Spider-Man die in Avengers: Doomsday? | 1.88 | -1.02 | 0.87 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.09 | 0.00 | 1.09 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.21 | 0.00 | 1.21 |