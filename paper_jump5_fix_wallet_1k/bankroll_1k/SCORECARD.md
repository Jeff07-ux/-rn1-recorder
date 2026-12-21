# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $36.11 (pessimistic $17.14, optimistic $47.65).
- **Fill PnL** (marked to mid): $44.62 on 83 fills, $1,648 traded.
- **Net:** $80.74, pessimistic $61.76. That is about $318 per day (pessimistic $243).
- **Hours with a positive net:** 6 of 7.

- **Open inventory now:** $403.13 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $71.28, pessimistic $52.30. Inventory at liquidation $393.67 against $403.13 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +8.07% (pessimistic +6.18%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $36.11 (pessimistic $17.14, optimistic $47.65).
- **Fill PnL** (marked to mid): $44.62 on 83 fills, $1,648 traded.
- **Net:** $80.74, pessimistic $61.76. That is about $318 per day (pessimistic $243).
- **Hours with a positive net:** 6 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.45 | -3.87 | 2.58 | -0.54 | -2.05 | 79 |
| 20261220/23 | 8 | 1 | 2.06 | -4.62 | -2.56 | -3.62 | -1.50 | 77 |
| 20261220/23 | 10 | 21 | 8.26 | -6.55 | 1.71 | -1.42 | -0.88 | 277 |
| 20261221/00 | 8 | 17 | 7.56 | 41.08 | 48.64 | 43.97 | +0.45 | 179 |
| 20261221/01 | 9 | 25 | 6.47 | 8.21 | 14.68 | 10.84 | +0.10 | 323 |
| 20261221/02 | 8 | 9 | 2.54 | 10.96 | 13.50 | 11.88 | -0.64 | 330 |
| 20261221/03 | 9 | 1 | 2.77 | -0.59 | 2.18 | 0.65 | +1.00 | 403 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.19 | -13.74 | -9.55 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.42 | -1.20 | -0.78 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 0.12 | 0.00 | 0.12 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Will Canada’s December 2026 unemployment rate be 6.4%? | 0.21 | 0.00 | 0.21 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 0.21 | 0.00 | 0.21 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.29 | 1.80 | 3.09 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 3.54 | 5.58 | 9.12 |
| Will Spider-Man die in Avengers: Doomsday? | 8.60 | 60.37 | 68.97 |