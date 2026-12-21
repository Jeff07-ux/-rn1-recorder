# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $19.73 (pessimistic $8.19, optimistic $24.50).
- **Fill PnL** (marked to mid): $-41.04 on 59 fills, $1,094 traded.
- **Net:** $-21.31, pessimistic $-32.86. That is about $-128 per day (pessimistic $-197).
- **Hours with a positive net:** 2 of 4.

- **Open inventory now:** $152.69 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-28.39, pessimistic $-39.93. Inventory at liquidation $145.61 against $152.69 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.13% (pessimistic -3.29%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (4.0 h of data).
- **Reward:** $19.73 (pessimistic $8.19, optimistic $24.50).
- **Fill PnL** (marked to mid): $-41.04 on 59 fills, $1,094 traded.
- **Net:** $-21.31, pessimistic $-32.86. That is about $-128 per day (pessimistic $-197).
- **Hours with a positive net:** 2 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 16 | 8.30 | -17.05 | -8.75 | -13.55 | -1.16 | 157 |
| 20261221/01 | 9 | 28 | 6.14 | -26.39 | -20.25 | -23.89 | +0.56 | 131 |
| 20261221/02 | 10 | 9 | 2.66 | -1.68 | 0.98 | -0.62 | -0.90 | 172 |
| 20261221/03 | 11 | 6 | 2.63 | 4.08 | 6.71 | 5.20 | -10.43 | 153 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.66 | -7.20 | -6.54 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.52 | -1.33 | -0.81 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.04 | 0.00 | 0.04 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 0.09 | 0.00 | 0.09 |
| Will Canada’s December 2026 unemployment rate be 6.4%? | 0.15 | 0.00 | 0.15 |
| Will JOLTS Job Openings be at least 8.0M in November? | 0.44 | 0.00 | 0.44 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.52 | 0.00 | 0.52 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.80 | 0.00 | 0.80 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 2.67 | 3.90 | 6.57 |