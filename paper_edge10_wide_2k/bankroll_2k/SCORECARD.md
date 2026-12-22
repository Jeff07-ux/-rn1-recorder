# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $4.04 (pessimistic $1.56, optimistic $6.30).
- **Fill PnL** (marked to mid): $-4.94 on 7 fills, $286 traded.
- **Net:** $-0.89, pessimistic $-3.37. That is about $-11 per day (pessimistic $-40).
- **Hours with a positive net:** 0 of 2.

- **Open inventory now:** $180.77 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-2.28, pessimistic $-4.76. Inventory at liquidation $179.38 against $180.77 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = -0.04% (pessimistic -0.17%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $4.04 (pessimistic $1.56, optimistic $6.30).
- **Fill PnL** (marked to mid): $-4.94 on 7 fills, $286 traded.
- **Net:** $-0.89, pessimistic $-3.37. That is about $-11 per day (pessimistic $-40).
- **Hours with a positive net:** 0 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/03 | 18 | 2 | 2.00 | -2.06 | -0.07 | -1.21 | -4.60 | 90 |
| 20261222/04 | 20 | 5 | 2.05 | -2.87 | -0.83 | -2.16 | -1.45 | 181 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 0.23 | -4.35 | -4.12 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.21 | -0.50 | -0.29 |
| Will the next GPT Sol model (6.3+) be released on December 23, 2026? | 0.00 | 0.00 | 0.00 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.02 | 0.00 | 0.02 |
| Will the average Ornn H200 rental price in January 2027 be above $7.00? | 0.12 | -0.09 | 0.03 |
| CIRG publishes a second statement by December 31, 2026? | 0.03 | 0.00 | 0.03 |
| Marco Rubio Republican nomination odds runner-up on December 31? | 0.03 | 0.00 | 0.03 |
| Will South Korea’s 2026 Annual Inflation be at least 3.0%? | 0.14 | 0.00 | 0.14 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.20 | 0.00 | 0.20 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.21 | 0.00 | 0.21 |
| Will Trump resign by end of 2027? | 0.21 | 0.00 | 0.21 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 0.24 | 0.00 | 0.24 |
| Will JOLTS Job Openings be between 7.6M and 7.7M in November? | 0.28 | 0.00 | 0.28 |
| Will Anthropic be the best AI lab on the Vals RSI Index at the end of December 2 | 0.31 | 0.00 | 0.31 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.85 | 0.00 | 0.85 |