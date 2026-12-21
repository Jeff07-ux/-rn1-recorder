# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $12.62 (pessimistic $5.14, optimistic $16.75).
- **Fill PnL** (marked to mid): $18.56 on 45 fills, $893 traded.
- **Net:** $31.18, pessimistic $23.70. That is about $249 per day (pessimistic $189).
- **Hours with a positive net:** 3 of 3.

- **Open inventory now:** $193.35 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $26.44, pessimistic $18.96. Inventory at liquidation $188.61 against $193.35 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +3.12% (pessimistic +2.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $12.62 (pessimistic $5.14, optimistic $16.75).
- **Fill PnL** (marked to mid): $18.56 on 45 fills, $893 traded.
- **Net:** $31.18, pessimistic $23.70. That is about $249 per day (pessimistic $189).
- **Hours with a positive net:** 3 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 10 | 27 | 6.75 | 11.58 | 18.33 | 14.30 | +0.65 | 75 |
| 20261221/02 | 10 | 11 | 2.89 | 2.47 | 5.36 | 3.62 | -0.47 | 138 |
| 20261221/03 | 11 | 7 | 2.98 | 4.52 | 7.49 | 5.78 | -5.79 | 193 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.36 | -1.20 | -0.84 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 0.52 | -1.33 | -0.81 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 0.09 | 0.00 | 0.09 |
| Will Canada’s December 2026 unemployment rate be 6.4%? | 0.15 | 0.00 | 0.15 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.20 | 0.00 | 0.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.52 | 0.00 | 0.52 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.80 | 0.00 | 0.80 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.82 | 0.00 | 0.82 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.56 | 0.00 | 1.56 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.56 | 0.00 | 1.56 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.14 | 3.48 | 4.62 |
| Will Spider-Man die in Avengers: Doomsday? | 1.05 | 20.35 | 21.40 |