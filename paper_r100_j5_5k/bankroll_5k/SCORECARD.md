# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $45.32 (pessimistic $18.54, optimistic $61.93).
- **Fill PnL** (marked to mid): $4.43 on 35 fills, $962 traded.
- **Net:** $49.75, pessimistic $22.97. That is about $294 per day (pessimistic $135).
- **Hours with a positive net:** 4 of 5.

- **Open inventory now:** $656.92 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $15.09, pessimistic $-11.69. Inventory at liquidation $622.26 against $656.92 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.99% (pessimistic +0.46%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $45.32 (pessimistic $18.54, optimistic $61.93).
- **Fill PnL** (marked to mid): $4.43 on 35 fills, $962 traded.
- **Net:** $49.75, pessimistic $22.97. That is about $294 per day (pessimistic $135).
- **Hours with a positive net:** 4 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 40 | 10 | 12.82 | 2.64 | 15.46 | 8.32 | -0.35 | 288 |
| 20261219/16 | 38 | 0 | 1.41 | 2.77 | 4.18 | 3.32 | +nan | 291 |
| 20261219/16 | 37 | 7 | 7.85 | 3.10 | 10.95 | 6.35 | -0.58 | 273 |
| 20261219/17 | 40 | 6 | 14.15 | 6.81 | 20.96 | 12.16 | -0.97 | 302 |
| 20261219/18 | 37 | 12 | 9.10 | -10.89 | -1.79 | -7.19 | -0.09 | 657 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.62 | -1.68 | -1.07 |
| Will the average Ornn H100 rental price in January 2027 be above $2.80? | 0.30 | -1.00 | -0.70 |
| Virginia enacts data center moratorium before 2028? | 0.41 | -0.50 | -0.09 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 0.47 | -0.50 | -0.03 |
| Will 2 Fed rate hikes happen in 2027? | 0.00 | 0.00 | 0.00 |
| Will the average Ornn H100 rental price in January 2027 be above $3.00? | 0.02 | 0.00 | 0.02 |
| Anthropic announces its own chip before 2028? | 0.03 | 0.00 | 0.03 |
| Howard Lutnick out as Secretary of Commerce by January 31, 2027? | 0.03 | 0.00 | 0.03 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 1.98 | 0.00 | 1.98 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 2.66 | -0.60 | 2.06 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 2.15 | 0.00 | 2.15 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 2.24 | 0.00 | 2.24 |
| Teyonah Parris as Monica Rambeau? | 2.29 | 2.00 | 4.29 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 4.93 | 0.00 | 4.93 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.33 | 5.60 | 5.93 |
| Will Spider-Man die in Avengers: Doomsday? | 6.60 | 0.44 | 7.04 |