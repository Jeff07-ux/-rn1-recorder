# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $2.00 (pessimistic $0.86, optimistic $3.44).
- **Fill PnL** (marked to mid): $-2.06 on 2 fills, $92 traded.
- **Net:** $-0.07, pessimistic $-1.21. That is about $-2 per day (pessimistic $-29).
- **Hours with a positive net:** 0 of 1.

- **Open inventory now:** $89.65 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-1.39, pessimistic $-2.53. Inventory at liquidation $88.33 against $89.65 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = -0.00% (pessimistic -0.06%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $2.00 (pessimistic $0.86, optimistic $3.44).
- **Fill PnL** (marked to mid): $-2.06 on 2 fills, $92 traded.
- **Net:** $-0.07, pessimistic $-1.21. That is about $-2 per day (pessimistic $-29).
- **Hours with a positive net:** 0 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/03 | 18 | 2 | 2.00 | -2.06 | -0.07 | -1.21 | -4.60 | 90 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.16 | -2.00 | -1.84 |
| Will the average Ornn H200 rental price in January 2027 be above $7.00? | 0.07 | -0.06 | 0.01 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| CIRG publishes a second statement by December 31, 2026? | 0.03 | 0.00 | 0.03 |
| Marco Rubio Republican nomination odds runner-up on December 31? | 0.03 | 0.00 | 0.03 |
| Will the median home value in Austin Metro be less than $397,000 on December 31? | 0.05 | 0.00 | 0.05 |
| Will the average Ornn B300 rental price in February 2027 be above $13.00? | 0.05 | 0.00 | 0.05 |
| Will Mariela Castro visit Türkiye by June 30, 2027? | 0.05 | 0.00 | 0.05 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.05 | 0.00 | 0.05 |
| Will the average Ornn B300 rental price in January 2027 be above $12.50? | 0.06 | 0.00 | 0.06 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 0.06 | 0.00 | 0.06 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.07 | 0.00 | 0.07 |
| Will South Korea’s 2026 Annual Inflation be at least 3.0%? | 0.14 | 0.00 | 0.14 |
| Will Anthropic be the best AI lab on the Vals RSI Index at the end of December 2 | 0.15 | 0.00 | 0.15 |
| Will JOLTS Job Openings be between 7.6M and 7.7M in November? | 0.20 | 0.00 | 0.20 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.74 | 0.00 | 0.74 |