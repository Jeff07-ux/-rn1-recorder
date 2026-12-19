# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $12.82 (pessimistic $5.68, optimistic $16.81).
- **Fill PnL** (marked to mid): $2.64 on 10 fills, $386 traded.
- **Net:** $15.46, pessimistic $8.32. That is about $371 per day (pessimistic $200).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $288.19 across 3 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.31% (pessimistic +0.17%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 40 markets with about $5,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $12.82 (pessimistic $5.68, optimistic $16.81).
- **Fill PnL** (marked to mid): $2.64 on 10 fills, $386 traded.
- **Net:** $15.46, pessimistic $8.32. That is about $371 per day (pessimistic $200).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 40 | 10 | 12.82 | 2.64 | 15.46 | 8.32 | -0.35 | 288 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Anthropic announces its own chip before 2028? | 0.03 | 0.00 | 0.03 |
| Will Anthropic have the best AI model at the end of December 2026? | 0.03 | 0.00 | 0.03 |
| Etched deal with a major AI lab announced before 2028? | 0.05 | 0.00 | 0.05 |
| Will the average Ornn H200 rental price in December 2026 be above $6.00? | 0.05 | 0.00 | 0.05 |
| Virginia enacts data center moratorium before 2028? | 0.05 | 0.00 | 0.05 |
| Will the average Ornn B300 rental price in January 2027 be above $11.00? | 0.05 | 0.00 | 0.05 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.06 | 0.00 | 0.06 |
| Will the average Ornn B300 rental price in December 2026 be above $11.00? | 0.06 | 0.00 | 0.06 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 0.45 | 0.00 | 0.45 |
| Will the 10-year Japanese government bond yield on the last reported day of 2026 | 0.46 | 0.00 | 0.46 |
| Teyonah Parris as Monica Rambeau? | 0.69 | -0.00 | 0.69 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 0.99 | 0.00 | 0.99 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 1.11 | 0.00 | 1.11 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.31 | 0.00 | 2.31 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.26 | 2.55 | 2.81 |
| Will Spider-Man die in Avengers: Doomsday? | 2.72 | 0.09 | 2.81 |