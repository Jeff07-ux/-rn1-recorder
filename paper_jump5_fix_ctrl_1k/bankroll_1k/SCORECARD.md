# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $6.49 (pessimistic $3.35, optimistic $9.19).
- **Fill PnL** (marked to mid): $-3.87 on 9 fills, $183 traded.
- **Net:** $2.62, pessimistic $-0.52. That is about $63 per day (pessimistic $-13).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $79.31 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-8.53, pessimistic $-11.67. Inventory at liquidation $68.16 against $79.31 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.26% (pessimistic -0.05%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $6.49 (pessimistic $3.35, optimistic $9.19).
- **Fill PnL** (marked to mid): $-3.87 on 9 fills, $183 traded.
- **Net:** $2.62, pessimistic $-0.52. That is about $63 per day (pessimistic $-13).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.49 | -3.87 | 2.62 | -0.52 | -2.05 | 79 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.37 | -4.55 | -4.18 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.39 | 0.00 | 0.39 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.43 | 0.00 | 0.43 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 0.62 | 0.00 | 0.62 |
| Anthropic announces its own chip before 2028? | 0.70 | 0.00 | 0.70 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.39 | 0.00 | 0.39 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.43 | 0.00 | 0.43 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 0.62 | 0.00 | 0.62 |
| Anthropic announces its own chip before 2028? | 0.70 | 0.00 | 0.70 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.80 | 0.00 | 0.80 |
| Will Spider-Man die in Avengers: Doomsday? | 2.69 | 0.68 | 3.38 |