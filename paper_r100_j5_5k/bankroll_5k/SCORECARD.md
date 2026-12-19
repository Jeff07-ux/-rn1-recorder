# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $67.53 (pessimistic $26.43, optimistic $88.69).
- **Fill PnL** (marked to mid): $-14.63 on 47 fills, $1,259 traded.
- **Net:** $52.90, pessimistic $11.79. That is about $209 per day (pessimistic $47).
- **Hours with a positive net:** 5 of 7.

- **Open inventory now:** $786.97 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $15.60, pessimistic $-25.51. Inventory at liquidation $749.67 against $786.97 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.06% (pessimistic +0.24%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $4,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $67.53 (pessimistic $26.43, optimistic $88.69).
- **Fill PnL** (marked to mid): $-14.63 on 47 fills, $1,259 traded.
- **Net:** $52.90, pessimistic $11.79. That is about $209 per day (pessimistic $47).
- **Hours with a positive net:** 5 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 40 | 10 | 12.82 | 2.64 | 15.46 | 8.32 | -0.35 | 288 |
| 20261219/16 | 38 | 0 | 1.41 | 2.77 | 4.18 | 3.32 | +nan | 291 |
| 20261219/16 | 37 | 7 | 7.85 | 3.10 | 10.95 | 6.35 | -0.58 | 273 |
| 20261219/17 | 40 | 6 | 14.15 | 6.81 | 20.96 | 12.16 | -0.97 | 302 |
| 20261219/18 | 37 | 12 | 9.10 | -10.89 | -1.79 | -7.19 | -0.09 | 657 |
| 20261219/19 | 36 | 10 | 12.08 | -21.34 | -9.27 | -18.26 | -0.31 | 738 |
| 20261219/20 | 36 | 2 | 10.14 | 2.28 | 12.42 | 7.08 | +0.38 | 787 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 0.63 | -3.63 | -3.00 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.85 | -2.10 | -1.26 |
| Will the average Ornn H100 rental price in January 2027 be above $2.80? | 0.46 | -1.00 | -0.54 |
| Will 2 Fed rate hikes happen in 2027? | 0.00 | 0.00 | 0.00 |
| Cloudflare warning revealed as an RSA weakness by March 31? | 0.02 | 0.00 | 0.02 |
| Anthropic announces its own chip before 2028? | 0.03 | 0.00 | 0.03 |
| Virginia enacts data center moratorium before 2028? | 0.53 | -0.50 | 0.03 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 1.75 | 0.35 | 2.10 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 2.15 | 0.00 | 2.15 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 2.24 | 0.00 | 2.24 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 2.92 | 0.00 | 2.92 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.33 | 5.60 | 5.93 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 6.03 | 0.98 | 7.01 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 8.73 | 0.00 | 8.73 |
| Will Spider-Man die in Avengers: Doomsday? | 8.20 | 1.40 | 9.60 |