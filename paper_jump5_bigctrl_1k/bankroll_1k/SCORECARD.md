# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $11.26 (pessimistic $4.50, optimistic $14.40).
- **Fill PnL** (marked to mid): $8.08 on 39 fills, $764 traded.
- **Net:** $19.34, pessimistic $12.58. That is about $232 per day (pessimistic $151).
- **Hours with a positive net:** 2 of 2.

- **Open inventory now:** $132.37 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-12.52, pessimistic $-19.28. Inventory at liquidation $100.51 against $132.37 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +1.93% (pessimistic +1.26%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $11.26 (pessimistic $4.50, optimistic $14.40).
- **Fill PnL** (marked to mid): $8.08 on 39 fills, $764 traded.
- **Net:** $19.34, pessimistic $12.58. That is about $232 per day (pessimistic $151).
- **Hours with a positive net:** 2 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 10 | 28 | 7.60 | 7.25 | 14.86 | 10.30 | +0.30 | 79 |
| 20261221/02 | 10 | 11 | 3.65 | 0.83 | 4.48 | 2.28 | -0.73 | 132 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 0.44 | -1.44 | -1.00 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.23 | -0.82 | -0.59 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.14 | -0.60 | -0.46 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.13 | 0.00 | 0.13 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.38 | 0.00 | 0.38 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 0.40 | 0.00 | 0.40 |
| Will JOLTS Job Openings be at least 8.0M in November? | 0.46 | 0.00 | 0.46 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.52 | 0.00 | 0.52 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.42 | 0.00 | 1.42 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.56 | 0.00 | 1.56 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.60 | 0.00 | 1.60 |
| Will Spider-Man die in Avengers: Doomsday? | 1.03 | 13.68 | 14.71 |