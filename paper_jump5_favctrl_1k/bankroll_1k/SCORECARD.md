# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $22.47 (pessimistic $9.37, optimistic $28.21).
- **Fill PnL** (marked to mid): $-42.00 on 61 fills, $1,114 traded.
- **Net:** $-19.52, pessimistic $-32.62. That is about $-117 per day (pessimistic $-196).
- **Hours with a positive net:** 2 of 4.

- **Open inventory now:** $157.26 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-27.06, pessimistic $-40.16. Inventory at liquidation $149.72 against $157.26 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -1.95% (pessimistic -3.26%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $22.47 (pessimistic $9.37, optimistic $28.21).
- **Fill PnL** (marked to mid): $-42.00 on 61 fills, $1,114 traded.
- **Net:** $-19.52, pessimistic $-32.62. That is about $-117 per day (pessimistic $-196).
- **Hours with a positive net:** 2 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 17 | 8.69 | -16.75 | -8.05 | -13.06 | -1.10 | 160 |
| 20261221/01 | 9 | 29 | 6.85 | -27.88 | -21.03 | -25.11 | +0.35 | 139 |
| 20261221/02 | 10 | 9 | 3.38 | -1.68 | 1.70 | -0.34 | -0.84 | 176 |
| 20261221/03 | 11 | 6 | 3.55 | 4.31 | 7.86 | 5.88 | -10.43 | 157 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.50 | -24.88 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.99 | -5.83 | -4.84 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.77 | -1.33 | -0.56 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will Canada’s December 2026 unemployment rate be 6.4%? | 0.21 | 0.00 | 0.21 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.21 | 0.00 | 0.21 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.52 | 0.00 | 0.52 |
| Will JOLTS Job Openings be at least 8.0M in November? | 0.93 | 0.00 | 0.93 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 2.67 | 3.90 | 6.57 |