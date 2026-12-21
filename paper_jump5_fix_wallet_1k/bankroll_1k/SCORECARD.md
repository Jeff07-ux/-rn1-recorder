# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $24.33 (pessimistic $12.35, optimistic $32.41).
- **Fill PnL** (marked to mid): $26.04 on 48 fills, $899 traded.
- **Net:** $50.37, pessimistic $38.39. That is about $392 per day (pessimistic $299).
- **Hours with a positive net:** 3 of 4.

- **Open inventory now:** $179.17 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $41.01, pessimistic $29.03. Inventory at liquidation $169.81 against $179.17 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +5.04% (pessimistic +3.84%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $24.33 (pessimistic $12.35, optimistic $32.41).
- **Fill PnL** (marked to mid): $26.04 on 48 fills, $899 traded.
- **Net:** $50.37, pessimistic $38.39. That is about $392 per day (pessimistic $299).
- **Hours with a positive net:** 3 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.45 | -3.87 | 2.58 | -0.54 | -2.05 | 79 |
| 20261220/23 | 8 | 1 | 2.06 | -4.62 | -2.56 | -3.62 | -1.50 | 77 |
| 20261220/23 | 10 | 21 | 8.26 | -6.55 | 1.71 | -1.42 | -0.88 | 277 |
| 20261221/00 | 8 | 17 | 7.56 | 41.08 | 48.64 | 43.97 | +0.45 | 179 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.27 | -11.00 | -7.73 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 0.12 | 0.00 | 0.12 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Cuban regime falls by December 31, 2027? | 0.23 | 0.00 | 0.23 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.25 | 0.00 | 0.25 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.31 | 0.00 | 0.31 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.09 | 0.00 | 1.09 |
| Anthropic announces its own chip before 2028? | 1.12 | 0.00 | 1.12 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.17 | 0.00 | 2.17 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.45 | 0.99 | 2.44 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.50 | 0.00 | 2.50 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.97 | 2.55 | 3.52 |
| Will Spider-Man die in Avengers: Doomsday? | 7.32 | 41.69 | 49.01 |