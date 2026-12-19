# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 3 (2.1 h of data).
- **Reward:** $22.07 (pessimistic $9.49, optimistic $30.85).
- **Fill PnL** (marked to mid): $8.51 on 17 fills, $465 traded.
- **Net:** $30.58, pessimistic $18.00. That is about $355 per day (pessimistic $209).
- **Hours with a positive net:** 3 of 3.

- **Open inventory now:** $273.33 across 5 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.61% (pessimistic +0.36%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (2.1 h of data).
- **Reward:** $22.07 (pessimistic $9.49, optimistic $30.85).
- **Fill PnL** (marked to mid): $8.51 on 17 fills, $465 traded.
- **Net:** $30.58, pessimistic $18.00. That is about $355 per day (pessimistic $209).
- **Hours with a positive net:** 3 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 40 | 10 | 12.82 | 2.64 | 15.46 | 8.32 | -0.35 | 288 |
| 20261219/16 | 38 | 0 | 1.41 | 2.77 | 4.18 | 3.32 | +nan | 291 |
| 20261219/16 | 37 | 7 | 7.85 | 3.10 | 10.95 | 6.35 | -0.58 | 273 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 0.75 | -1.49 | -0.74 |
| Virginia enacts data center moratorium before 2028? | 0.22 | -0.50 | -0.28 |
| Will 2 Fed rate hikes happen in 2027? | 0.00 | 0.00 | 0.00 |
| Will the average Ornn H100 rental price in January 2027 be above $3.00? | 0.02 | 0.00 | 0.02 |
| Anthropic announces its own chip before 2028? | 0.03 | 0.00 | 0.03 |
| Will Anthropic have the best AI model at the end of December 2026? | 0.04 | 0.00 | 0.04 |
| Will the average Ornn H100 rental price in January 2027 be above $2.90? | 0.05 | 0.00 | 0.05 |
| Will the average Ornn B300 rental price in January 2027 be above $11.00? | 0.05 | 0.00 | 0.05 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 0.91 | 0.00 | 0.91 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 0.96 | 0.00 | 0.96 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 1.37 | 0.00 | 1.37 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 1.40 | 0.00 | 1.40 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.31 | 0.00 | 2.31 |
| Will Spider-Man die in Avengers: Doomsday? | 3.83 | -0.09 | 3.74 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.33 | 5.60 | 5.93 |
| Teyonah Parris as Monica Rambeau? | 1.13 | 5.00 | 6.13 |