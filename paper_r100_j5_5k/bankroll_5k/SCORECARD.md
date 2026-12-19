# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $57.39 (pessimistic $21.62, optimistic $72.78).
- **Fill PnL** (marked to mid): $-16.91 on 45 fills, $1,212 traded.
- **Net:** $40.48, pessimistic $4.71. That is about $192 per day (pessimistic $22).
- **Hours with a positive net:** 4 of 6.

- **Open inventory now:** $737.99 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $6.41, pessimistic $-29.36. Inventory at liquidation $703.92 against $737.99 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.81% (pessimistic +0.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $4,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.1 h of data).
- **Reward:** $57.39 (pessimistic $21.62, optimistic $72.78).
- **Fill PnL** (marked to mid): $-16.91 on 45 fills, $1,212 traded.
- **Net:** $40.48, pessimistic $4.71. That is about $192 per day (pessimistic $22).
- **Hours with a positive net:** 4 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 40 | 10 | 12.82 | 2.64 | 15.46 | 8.32 | -0.35 | 288 |
| 20261219/16 | 38 | 0 | 1.41 | 2.77 | 4.18 | 3.32 | +nan | 291 |
| 20261219/16 | 37 | 7 | 7.85 | 3.10 | 10.95 | 6.35 | -0.58 | 273 |
| 20261219/17 | 40 | 6 | 14.15 | 6.81 | 20.96 | 12.16 | -0.97 | 302 |
| 20261219/18 | 37 | 12 | 9.10 | -10.89 | -1.79 | -7.19 | -0.09 | 657 |
| 20261219/19 | 36 | 10 | 12.08 | -21.34 | -9.27 | -18.26 | -0.31 | 738 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 0.46 | -3.63 | -3.17 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.74 | -2.10 | -1.36 |
| Will the average Ornn H100 rental price in January 2027 be above $2.80? | 0.42 | -1.00 | -0.58 |
| Virginia enacts data center moratorium before 2028? | 0.48 | -0.50 | -0.02 |
| Will 2 Fed rate hikes happen in 2027? | 0.00 | 0.00 | 0.00 |
| Will the average Ornn H100 rental price in January 2027 be above $3.00? | 0.02 | 0.00 | 0.02 |
| Anthropic announces its own chip before 2028? | 0.03 | 0.00 | 0.03 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 2.15 | 0.00 | 2.15 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 2.24 | 0.00 | 2.24 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 1.59 | 0.75 | 2.34 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 2.51 | 0.00 | 2.51 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 5.88 | 0.00 | 5.88 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.33 | 5.60 | 5.93 |
| Will Spider-Man die in Avengers: Doomsday? | 6.87 | -0.52 | 6.35 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 6.03 | 0.98 | 7.01 |