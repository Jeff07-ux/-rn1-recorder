# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $17.10 (pessimistic $7.06, optimistic $20.59).
- **Fill PnL** (marked to mid): $-45.12 on 53 fills, $1,030 traded.
- **Net:** $-28.02, pessimistic $-38.06. That is about $-224 per day (pessimistic $-304).
- **Hours with a positive net:** 1 of 3.

- **Open inventory now:** $171.59 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-41.02, pessimistic $-51.06. Inventory at liquidation $158.59 against $171.59 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.80% (pessimistic -3.81%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $17.10 (pessimistic $7.06, optimistic $20.59).
- **Fill PnL** (marked to mid): $-45.12 on 53 fills, $1,030 traded.
- **Net:** $-28.02, pessimistic $-38.06. That is about $-224 per day (pessimistic $-304).
- **Hours with a positive net:** 1 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 16 | 8.30 | -17.05 | -8.75 | -13.55 | -1.16 | 157 |
| 20261221/01 | 9 | 28 | 6.14 | -26.39 | -20.25 | -23.89 | +0.56 | 131 |
| 20261221/02 | 10 | 9 | 2.66 | -1.68 | 0.98 | -0.62 | -0.90 | 172 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -24.82 | -22.41 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.44 | -8.10 | -7.66 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.11 | -0.82 | -0.71 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.04 | 0.00 | 0.04 |
| Will JOLTS Job Openings be at least 8.0M in November? | 0.23 | 0.00 | 0.23 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.25 | 0.00 | 0.25 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 0.40 | 0.00 | 0.40 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.52 | 0.00 | 0.52 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.67 | 0.00 | 0.67 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.98 | -0.14 | 1.83 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |