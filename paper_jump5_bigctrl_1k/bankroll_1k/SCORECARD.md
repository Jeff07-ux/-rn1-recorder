# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/01.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $20.55 (pessimistic $8.72, optimistic $27.92).
- **Fill PnL** (marked to mid): $11.47 on 55 fills, $1,074 traded.
- **Net:** $32.02, pessimistic $20.19. That is about $189 per day (pessimistic $119).
- **Hours with a positive net:** 5 of 5.

- **Open inventory now:** $158.06 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $24.61, pessimistic $12.78. Inventory at liquidation $150.65 against $158.06 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +3.20% (pessimistic +2.02%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $20.55 (pessimistic $8.72, optimistic $27.92).
- **Fill PnL** (marked to mid): $11.47 on 55 fills, $1,074 traded.
- **Net:** $32.02, pessimistic $20.19. That is about $189 per day (pessimistic $119).
- **Hours with a positive net:** 5 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/01 | 10 | 28 | 7.60 | 7.25 | 14.86 | 10.30 | +0.30 | 79 |
| 20261221/02 | 10 | 11 | 3.65 | 0.83 | 4.48 | 2.28 | -0.73 | 132 |
| 20261221/03 | 11 | 7 | 3.84 | 5.02 | 8.86 | 6.70 | -5.79 | 183 |
| 20261221/04 | 10 | 6 | 3.51 | -2.02 | 1.49 | -0.35 | -4.67 | 101 |
| 20261221/04 | 11 | 3 | 1.95 | 0.39 | 2.34 | 1.25 | -0.49 | 158 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.88 | -4.00 | -3.12 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.21 | -1.89 | -1.67 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.07 | -2.74 | -1.67 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.8%? | 1.17 | -1.39 | -0.22 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.04 | 0.00 | 0.04 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will JOLTS Job Openings be at least 8.0M in November? | 1.38 | 0.00 | 1.38 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 0.43 | 0.97 | 1.40 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 1.56 | 0.00 | 1.56 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.60 | 0.00 | 1.60 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.71 | 0.00 | 1.71 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 1.50 | 6.52 | 8.02 |
| Will Spider-Man die in Avengers: Doomsday? | 1.55 | 14.79 | 16.34 |