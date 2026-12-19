# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $36.22 (pessimistic $14.83, optimistic $48.84).
- **Fill PnL** (marked to mid): $15.32 on 23 fills, $596 traded.
- **Net:** $51.54, pessimistic $30.15. That is about $403 per day (pessimistic $236).
- **Hours with a positive net:** 4 of 4.

- **Open inventory now:** $302.03 across 6 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.03% (pessimistic +0.60%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 40 markets with about $4,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $36.22 (pessimistic $14.83, optimistic $48.84).
- **Fill PnL** (marked to mid): $15.32 on 23 fills, $596 traded.
- **Net:** $51.54, pessimistic $30.15. That is about $403 per day (pessimistic $236).
- **Hours with a positive net:** 4 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 40 | 10 | 12.82 | 2.64 | 15.46 | 8.32 | -0.35 | 288 |
| 20261219/16 | 38 | 0 | 1.41 | 2.77 | 4.18 | 3.32 | +nan | 291 |
| 20261219/16 | 37 | 7 | 7.85 | 3.10 | 10.95 | 6.35 | -0.58 | 273 |
| 20261219/17 | 40 | 6 | 14.15 | 6.81 | 20.96 | 12.16 | -0.97 | 302 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Virginia enacts data center moratorium before 2028? | 0.34 | -0.50 | -0.16 |
| Will 2 Fed rate hikes happen in 2027? | 0.00 | 0.00 | 0.00 |
| Will the average Ornn H100 rental price in January 2027 be above $3.00? | 0.02 | 0.00 | 0.02 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.45 | -0.42 | 0.03 |
| Anthropic announces its own chip before 2028? | 0.03 | 0.00 | 0.03 |
| Howard Lutnick out as Secretary of Commerce by January 31, 2027? | 0.03 | 0.00 | 0.03 |
| P vs BQP not solved by end of 2027? | 0.03 | 0.00 | 0.03 |
| Will Anthropic have the best AI model at the end of December 2026? | 0.04 | 0.00 | 0.04 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 1.66 | 0.00 | 1.66 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 1.86 | 0.00 | 1.86 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 2.15 | 0.00 | 2.15 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 2.24 | 0.00 | 2.24 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 4.07 | 0.00 | 4.07 |
| Will Spider-Man die in Avengers: Doomsday? | 5.76 | 0.04 | 5.80 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.33 | 5.60 | 5.93 |
| Teyonah Parris as Monica Rambeau? | 1.90 | 11.50 | 13.40 |