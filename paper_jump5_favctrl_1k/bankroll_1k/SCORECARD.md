# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $18.92 (pessimistic $7.80, optimistic $22.86).
- **Fill PnL** (marked to mid): $-46.30 on 55 fills, $1,050 traded.
- **Net:** $-27.38, pessimistic $-38.50. That is about $-219 per day (pessimistic $-308).
- **Hours with a positive net:** 1 of 3.

- **Open inventory now:** $175.93 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-44.72, pessimistic $-55.84. Inventory at liquidation $158.59 against $175.93 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.74% (pessimistic -3.85%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $18.92 (pessimistic $7.80, optimistic $22.86).
- **Fill PnL** (marked to mid): $-46.30 on 55 fills, $1,050 traded.
- **Net:** $-27.38, pessimistic $-38.50. That is about $-219 per day (pessimistic $-308).
- **Hours with a positive net:** 1 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 17 | 8.69 | -16.75 | -8.05 | -13.06 | -1.10 | 160 |
| 20261221/01 | 9 | 29 | 6.85 | -27.88 | -21.03 | -25.11 | +0.35 | 139 |
| 20261221/02 | 10 | 9 | 3.38 | -1.68 | 1.70 | -0.34 | -0.84 | 176 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.62 | -27.15 | -24.53 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.71 | -6.96 | -6.24 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.23 | -0.82 | -0.59 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.38 | 0.00 | 0.38 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.38 | 0.00 | 0.38 |
| Will JOLTS Job Openings be at least 8.0M in November? | 0.46 | 0.00 | 0.46 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.52 | 0.00 | 0.52 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.42 | 0.00 | 1.42 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.98 | -0.14 | 1.83 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |