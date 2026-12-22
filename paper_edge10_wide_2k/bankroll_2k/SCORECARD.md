# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $6.38 (pessimistic $2.29, optimistic $9.38).
- **Fill PnL** (marked to mid): $-4.73 on 8 fills, $287 traded.
- **Net:** $1.64, pessimistic $-2.44. That is about $13 per day (pessimistic $-19).
- **Hours with a positive net:** 1 of 3.

- **Open inventory now:** $182.31 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-0.36, pessimistic $-4.44. Inventory at liquidation $180.31 against $182.31 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +0.08% (pessimistic -0.12%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $6.38 (pessimistic $2.29, optimistic $9.38).
- **Fill PnL** (marked to mid): $-4.73 on 8 fills, $287 traded.
- **Net:** $1.64, pessimistic $-2.44. That is about $13 per day (pessimistic $-19).
- **Hours with a positive net:** 1 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/03 | 18 | 2 | 2.00 | -2.06 | -0.07 | -1.21 | -4.60 | 90 |
| 20261222/04 | 20 | 5 | 2.05 | -2.87 | -0.83 | -2.16 | -1.45 | 181 |
| 20261222/05 | 19 | 1 | 2.33 | 0.20 | 2.54 | 0.93 | +1.50 | 182 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 0.41 | -4.55 | -4.14 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.25 | -0.50 | -0.25 |
| Will the next GPT Sol model (6.3+) be released on December 23, 2026? | 0.00 | 0.00 | 0.00 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.01 | 0.00 | 0.01 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.02 | 0.00 | 0.02 |
| CIRG publishes a second statement by December 31, 2026? | 0.03 | 0.00 | 0.03 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.03 | 0.00 | 0.03 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.33 | 0.00 | 0.33 |
| Will the average Ornn H200 rental price in January 2027 be above $7.00? | 0.24 | 0.13 | 0.37 |
| Will Trump resign by end of 2027? | 0.38 | 0.00 | 0.38 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.40 | 0.00 | 0.40 |
| Will Catherine Pollard be the interim UN Secretary-General? | 0.26 | 0.19 | 0.45 |
| Will Anthropic be the best AI lab on the Vals RSI Index at the end of December 2 | 0.46 | 0.00 | 0.46 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 0.50 | 0.00 | 0.50 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.89 | 0.00 | 0.89 |