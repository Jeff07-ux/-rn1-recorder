# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $31.11 (pessimistic $15.52, optimistic $40.50).
- **Fill PnL** (marked to mid): $39.77 on 82 fills, $1,516 traded.
- **Net:** $70.89, pessimistic $55.29. That is about $416 per day (pessimistic $325).
- **Hours with a positive net:** 4 of 5.

- **Open inventory now:** $241.43 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $62.49, pessimistic $46.89. Inventory at liquidation $233.03 against $241.43 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.09% (pessimistic +5.53%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $31.11 (pessimistic $15.52, optimistic $40.50).
- **Fill PnL** (marked to mid): $39.77 on 82 fills, $1,516 traded.
- **Net:** $70.89, pessimistic $55.29. That is about $416 per day (pessimistic $325).
- **Hours with a positive net:** 4 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.49 | -3.87 | 2.62 | -0.52 | -2.05 | 79 |
| 20261220/23 | 8 | 1 | 2.06 | -4.62 | -2.56 | -3.62 | -1.50 | 77 |
| 20261220/23 | 10 | 24 | 8.37 | -4.15 | 4.23 | 1.05 | -1.18 | 301 |
| 20261221/00 | 8 | 17 | 8.42 | 44.20 | 52.62 | 47.72 | +0.45 | 208 |
| 20261221/01 | 8 | 31 | 5.76 | 8.21 | 13.98 | 10.66 | +0.33 | 241 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.37 | -4.55 | -4.18 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.63 | -5.04 | -0.41 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 0.12 | 0.00 | 0.12 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Cuban regime falls by December 31, 2027? | 0.23 | 0.00 | 0.23 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.25 | 0.00 | 0.25 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.04 | 0.00 | 1.04 |
| Anthropic announces its own chip before 2028? | 1.12 | 0.00 | 1.12 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.99 | 0.00 | 1.99 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 2.54 | 2.42 | 4.96 |
| Will Spider-Man die in Avengers: Doomsday? | 8.66 | 51.64 | 60.30 |