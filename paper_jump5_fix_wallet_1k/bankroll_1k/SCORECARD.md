# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/22.

## Since start
- **Hours replayed:** 3 (2.1 h of data).
- **Reward:** $16.77 (pessimistic $9.46, optimistic $23.66).
- **Fill PnL** (marked to mid): $-15.04 on 31 fills, $514 traded.
- **Net:** $1.73, pessimistic $-5.58. That is about $20 per day (pessimistic $-64).
- **Hours with a positive net:** 2 of 3.

- **Open inventory now:** $277.11 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-31.73, pessimistic $-39.04. Inventory at liquidation $243.65 against $277.11 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.17% (pessimistic -0.56%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (2.1 h of data).
- **Reward:** $16.77 (pessimistic $9.46, optimistic $23.66).
- **Fill PnL** (marked to mid): $-15.04 on 31 fills, $514 traded.
- **Net:** $1.73, pessimistic $-5.58. That is about $20 per day (pessimistic $-64).
- **Hours with a positive net:** 2 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/22 | 10 | 9 | 6.45 | -3.87 | 2.58 | -0.54 | -2.05 | 79 |
| 20261220/23 | 8 | 1 | 2.06 | -4.62 | -2.56 | -3.62 | -1.50 | 77 |
| 20261220/23 | 10 | 21 | 8.26 | -6.55 | 1.71 | -1.42 | -0.88 | 277 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.91 | -13.00 | -11.09 |
| Will Ignacio de Hoces be the next Spanish Minister of Defence? | 0.33 | -4.55 | -4.22 |
| Will Spider-Man die in Avengers: Doomsday? | 6.04 | -6.03 | 0.01 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.02 | 0.00 | 0.02 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 0.12 | 0.00 | 0.12 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.15 | 0.00 | 0.15 |
| Cuban regime falls by December 31, 2027? | 0.23 | 0.00 | 0.23 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.25 | 0.00 | 0.25 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 0.35 | 0.00 | 0.35 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.43 | 0.00 | 0.43 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.96 | 0.00 | 0.96 |
| Anthropic announces its own chip before 2028? | 1.12 | 0.00 | 1.12 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.06 | 0.00 | 2.06 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.01 | 3.44 | 4.46 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.24 | 5.10 | 5.34 |