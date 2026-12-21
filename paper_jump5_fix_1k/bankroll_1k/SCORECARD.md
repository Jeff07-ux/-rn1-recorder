# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $63.58 (pessimistic $28.64, optimistic $82.04).
- **Fill PnL** (marked to mid): $-76.42 on 71 fills, $1,313 traded.
- **Net:** $-12.84, pessimistic $-47.78. That is about $-28 per day (pessimistic $-102).
- **Hours with a positive net:** 7 of 13.

- **Open inventory now:** $221.16 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-44.67, pessimistic $-79.61. Inventory at liquidation $189.33 against $221.16 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -1.28% (pessimistic -4.78%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $63.58 (pessimistic $28.64, optimistic $82.04).
- **Fill PnL** (marked to mid): $-76.42 on 71 fills, $1,313 traded.
- **Net:** $-12.84, pessimistic $-47.78. That is about $-28 per day (pessimistic $-102).
- **Hours with a positive net:** 7 of 13.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/12 | 10 | 9 | 6.80 | -3.69 | 3.11 | -0.94 | -2.40 | 158 |
| 20261220/13 | 9 | 12 | 3.03 | 3.08 | 6.11 | 4.52 | +0.60 | 217 |
| 20261220/17 | 7 | 0 | 0.36 | 1.00 | 1.36 | 1.16 | +nan | 218 |
| 20261220/18 | 7 | 8 | 5.59 | -14.19 | -8.60 | -11.04 | -4.46 | 152 |
| 20261220/19 | 8 | 3 | 5.89 | 2.32 | 8.21 | 4.56 | -1.73 | 95 |
| 20261220/20 | 9 | 6 | 6.69 | -20.16 | -13.47 | -17.22 | -1.04 | 256 |
| 20261220/21 | 8 | 6 | 5.36 | -6.10 | -0.74 | -3.63 | +0.51 | 318 |
| 20261220/22 | 7 | 3 | 3.82 | -33.95 | -30.13 | -32.12 | -0.56 | 290 |
| 20261220/23 | 8 | 0 | 1.95 | -9.95 | -8.00 | -9.02 | +nan | 280 |
| 20261220/23 | 9 | 4 | 5.59 | -15.56 | -9.97 | -12.44 | -8.88 | 337 |
| 20261221/00 | 8 | 9 | 6.53 | 22.05 | 28.58 | 24.54 | -0.30 | 153 |
| 20261221/01 | 11 | 8 | 8.71 | -2.61 | 6.09 | 1.22 | -0.50 | 202 |
| 20261221/02 | 9 | 3 | 3.26 | 1.35 | 4.60 | 2.63 | -1.32 | 221 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 14.76 | -32.27 | -17.52 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.35 | -12.57 | -10.21 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.00 | -3.56 | -2.56 |
| Anthropic announces its own chip before 2028? | 3.22 | -5.00 | -1.78 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 1.59 | -2.35 | -0.75 |
| Will the Ornn H200 Index be between $5.50 and $6.00 on December 31, 2026? | 0.01 | 0.00 | 0.01 |
| Will JOLTS Job Openings be below 7.4M in November? | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 0.64 | 0.76 | 1.40 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.98 | -0.14 | 1.83 |
| Will Mexico GDP growth in Q4 2026 be between 2.0% and 2.5%? | 1.25 | 0.64 | 1.88 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 2.31 | 0.00 | 2.31 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.99 | 0.00 | 2.99 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 3.10 | 0.00 | 3.10 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 5.32 | 0.00 | 5.32 |