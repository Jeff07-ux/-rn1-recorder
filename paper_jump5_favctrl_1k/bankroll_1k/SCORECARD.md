# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $8.69 (pessimistic $3.69, optimistic $10.04).
- **Fill PnL** (marked to mid): $-16.75 on 17 fills, $377 traded.
- **Net:** $-8.05, pessimistic $-13.06. That is about $-193 per day (pessimistic $-313).
- **Hours with a positive net:** 0 of 1.

- **Open inventory now:** $160.04 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-26.96, pessimistic $-31.97. Inventory at liquidation $141.13 against $160.04 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.81% (pessimistic -1.31%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $8.69 (pessimistic $3.69, optimistic $10.04).
- **Fill PnL** (marked to mid): $-16.75 on 17 fills, $377 traded.
- **Net:** $-8.05, pessimistic $-13.06. That is about $-193 per day (pessimistic $-313).
- **Hours with a positive net:** 0 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 17 | 8.69 | -16.75 | -8.05 | -13.06 | -1.10 | 160 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.57 | -12.70 | -12.13 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.54 | -3.00 | -1.46 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.05 | 0.00 | 0.05 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.38 | 0.00 | 0.38 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.52 | -0.03 | 0.49 |
| Will Spider-Man die in Avengers: Doomsday? | 1.88 | -1.02 | 0.87 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.05 | 0.00 | 0.05 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.38 | 0.00 | 0.38 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.44 | 0.00 | 0.44 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.52 | -0.03 | 0.49 |
| Will Spider-Man die in Avengers: Doomsday? | 1.88 | -1.02 | 0.87 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.09 | 0.00 | 1.09 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.21 | 0.00 | 1.21 |