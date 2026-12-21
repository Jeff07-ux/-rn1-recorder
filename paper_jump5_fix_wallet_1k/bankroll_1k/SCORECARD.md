# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $33.34 (pessimistic $15.89, optimistic $43.43).
- **Fill PnL** (marked to mid): $45.22 on 82 fills, $1,574 traded.
- **Net:** $78.55, pessimistic $61.11. That is about $371 per day (pessimistic $288).
- **Hours with a positive net:** 5 of 6.

- **Open inventory now:** $329.72 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $40.31, pessimistic $22.87. Inventory at liquidation $291.48 against $329.72 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.86% (pessimistic +6.11%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $33.34 (pessimistic $15.89, optimistic $43.43).
- **Fill PnL** (marked to mid): $45.22 on 82 fills, $1,574 traded.
- **Net:** $78.55, pessimistic $61.11. That is about $371 per day (pessimistic $288).
- **Hours with a positive net:** 5 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.45 | -3.87 | 2.58 | -0.54 | -2.05 | 79 |
| 20261220/23 | 8 | 1 | 2.06 | -4.62 | -2.56 | -3.62 | -1.50 | 77 |
| 20261220/23 | 10 | 21 | 8.26 | -6.55 | 1.71 | -1.42 | -0.88 | 277 |
| 20261221/00 | 8 | 17 | 7.56 | 41.08 | 48.64 | 43.97 | +0.45 | 179 |
| 20261221/01 | 9 | 25 | 6.47 | 8.21 | 14.68 | 10.84 | +0.10 | 323 |
| 20261221/02 | 8 | 9 | 2.54 | 10.96 | 13.50 | 11.88 | -0.64 | 330 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 4.19 | -13.74 | -9.55 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 0.12 | 0.00 | 0.12 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Cuban regime falls by December 31, 2027? | 0.23 | 0.00 | 0.23 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.25 | 0.00 | 0.25 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.42 | 0.00 | 1.42 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.24 | 0.60 | 1.84 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 2.90 | 3.52 | 6.42 |
| Will Spider-Man die in Avengers: Doomsday? | 8.30 | 63.62 | 71.92 |