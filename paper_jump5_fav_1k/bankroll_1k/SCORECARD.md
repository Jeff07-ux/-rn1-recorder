# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $28.85 (pessimistic $12.37, optimistic $37.59).
- **Fill PnL** (marked to mid): $-35.55 on 73 fills, $1,318 traded.
- **Net:** $-6.70, pessimistic $-23.19. That is about $-27 per day (pessimistic $-92).
- **Hours with a positive net:** 4 of 7.

- **Open inventory now:** $96.30 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-29.63, pessimistic $-46.12. Inventory at liquidation $73.37 against $96.30 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.67% (pessimistic -2.32%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $28.85 (pessimistic $12.37, optimistic $37.59).
- **Fill PnL** (marked to mid): $-35.55 on 73 fills, $1,318 traded.
- **Net:** $-6.70, pessimistic $-23.19. That is about $-27 per day (pessimistic $-92).
- **Hours with a positive net:** 4 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/00 | 10 | 16 | 8.30 | -17.05 | -8.75 | -13.55 | -1.16 | 157 |
| 20261221/01 | 9 | 28 | 6.14 | -26.39 | -20.25 | -23.89 | +0.56 | 131 |
| 20261221/02 | 10 | 9 | 2.66 | -1.68 | 0.98 | -0.62 | -0.90 | 172 |
| 20261221/03 | 11 | 6 | 2.63 | 4.08 | 6.71 | 5.20 | -10.43 | 153 |
| 20261221/04 | 10 | 5 | 2.66 | -4.46 | -1.80 | -3.21 | -5.81 | 141 |
| 20261221/04 | 10 | 3 | 1.39 | -0.25 | 1.14 | 0.35 | -0.49 | 197 |
| 20261221/05 | 9 | 6 | 5.08 | 10.19 | 15.27 | 12.53 | -3.50 | 96 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 2.41 | -25.17 | -22.76 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.61 | -11.24 | -8.63 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.90 | -4.00 | -3.10 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.02 | 0.00 | 0.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will between 188 and 189 Deputies vote “Yes” in Feijóo’s first investiture vote? | 0.04 | 0.00 | 0.04 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.95 | 0.00 | 0.95 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 1.02 | 0.00 | 1.02 |
| Will India’s Unemployment Rate increase in December? | 1.02 | 0.00 | 1.02 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | 0.00 | 2.03 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.47 | 0.65 | 2.12 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.66 | 0.00 | 2.66 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.10 | 6.00 | 7.10 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 3.86 | 5.64 | 9.50 |