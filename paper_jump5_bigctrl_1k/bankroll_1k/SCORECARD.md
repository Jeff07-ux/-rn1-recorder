# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $15.10 (pessimistic $6.19, optimistic $20.11).
- **Fill PnL** (marked to mid): $13.10 on 46 fills, $902 traded.
- **Net:** $28.20, pessimistic $19.28. That is about $225 per day (pessimistic $154).
- **Hours with a positive net:** 3 of 3.

- **Open inventory now:** $182.64 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $23.60, pessimistic $14.68. Inventory at liquidation $178.04 against $182.64 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.82% (pessimistic +1.93%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $15.10 (pessimistic $6.19, optimistic $20.11).
- **Fill PnL** (marked to mid): $13.10 on 46 fills, $902 traded.
- **Net:** $28.20, pessimistic $19.28. That is about $225 per day (pessimistic $154).
- **Hours with a positive net:** 3 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 10 | 28 | 7.60 | 7.25 | 14.86 | 10.30 | +0.30 | 79 |
| 20261221/02 | 10 | 11 | 3.65 | 0.83 | 4.48 | 2.28 | -0.73 | 132 |
| 20261221/03 | 11 | 7 | 3.84 | 5.02 | 8.86 | 6.70 | -5.79 | 183 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.42 | -1.20 | -0.78 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.77 | -1.33 | -0.56 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.13 | 0.00 | 0.13 |
| Will Canada’s December 2026 unemployment rate be 6.4%? | 0.21 | 0.00 | 0.21 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.21 | 0.00 | 0.21 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 0.21 | 0.00 | 0.21 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Will JOLTS Job Openings be at least 8.0M in November? | 0.93 | 0.00 | 0.93 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.56 | 0.00 | 1.56 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.60 | 0.00 | 1.60 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.14 | 3.48 | 4.62 |
| Will Spider-Man die in Avengers: Doomsday? | 1.33 | 14.88 | 16.21 |