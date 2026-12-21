# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $37.30 (pessimistic $18.02, optimistic $49.19).
- **Fill PnL** (marked to mid): $48.80 on 92 fills, $1,750 traded.
- **Net:** $86.09, pessimistic $66.82. That is about $339 per day (pessimistic $263).
- **Hours with a positive net:** 6 of 7.

- **Open inventory now:** $271.44 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $78.89, pessimistic $59.62. Inventory at liquidation $264.24 against $271.44 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +8.61% (pessimistic +6.68%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $37.30 (pessimistic $18.02, optimistic $49.19).
- **Fill PnL** (marked to mid): $48.80 on 92 fills, $1,750 traded.
- **Net:** $86.09, pessimistic $66.82. That is about $339 per day (pessimistic $263).
- **Hours with a positive net:** 6 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.49 | -3.87 | 2.62 | -0.52 | -2.05 | 79 |
| 20261220/23 | 8 | 1 | 2.06 | -4.62 | -2.56 | -3.62 | -1.50 | 77 |
| 20261220/23 | 10 | 24 | 8.37 | -4.15 | 4.23 | 1.05 | -1.18 | 301 |
| 20261221/00 | 8 | 17 | 8.42 | 44.20 | 52.62 | 47.72 | +0.45 | 208 |
| 20261221/01 | 8 | 31 | 5.76 | 8.21 | 13.98 | 10.66 | +0.33 | 241 |
| 20261221/02 | 9 | 9 | 3.04 | 4.88 | 7.93 | 5.98 | -0.64 | 207 |
| 20261221/03 | 10 | 1 | 3.14 | 4.14 | 7.28 | 5.54 | +1.00 | 271 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.37 | -4.55 | -4.18 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.42 | -1.20 | -0.78 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.63 | -5.04 | -0.41 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 0.12 | 0.00 | 0.12 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Canada’s December 2026 unemployment rate be 6.4%? | 0.21 | 0.00 | 0.21 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 0.21 | 0.00 | 0.21 |
| Anthropic announces its own chip before 2028? | 1.12 | 0.00 | 1.12 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.29 | 1.80 | 3.09 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 3.68 | 5.58 | 9.26 |
| Will Spider-Man die in Avengers: Doomsday? | 9.25 | 55.85 | 65.10 |