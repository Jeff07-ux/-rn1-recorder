# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 9 (7.2 h of data).
- **Reward:** $80.34 (pessimistic $31.85, optimistic $106.93).
- **Fill PnL** (marked to mid): $-19.49 on 53 fills, $1,385 traded.
- **Net:** $60.84, pessimistic $12.36. That is about $204 per day (pessimistic $41).
- **Hours with a positive net:** 7 of 9.

- **Open inventory now:** $908.82 across 18 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $31.71, pessimistic $-16.77. Inventory at liquidation $879.69 against $908.82 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.22% (pessimistic +0.25%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 37 markets with about $4,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (7.2 h of data).
- **Reward:** $80.34 (pessimistic $31.85, optimistic $106.93).
- **Fill PnL** (marked to mid): $-19.49 on 53 fills, $1,385 traded.
- **Net:** $60.84, pessimistic $12.36. That is about $204 per day (pessimistic $41).
- **Hours with a positive net:** 7 of 9.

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
| 20261219/21 | 38 | 3 | 7.79 | -1.80 | 5.99 | 1.47 | +1.60 | 861 |
| 20261219/21 | 37 | 3 | 5.01 | -3.05 | 1.96 | -0.90 | -0.11 | 909 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 0.78 | -3.63 | -2.85 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 3.16 | -5.97 | -2.80 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 0.50 | -2.07 | -1.57 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 0.85 | -1.50 | -0.65 |
| Will the average Ornn H100 rental price in January 2027 be above $2.80? | 0.54 | -1.00 | -0.46 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.96 | -1.26 | -0.30 |
| Will 2 Fed rate hikes happen in 2027? | 0.00 | 0.00 | 0.00 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 2.24 | 0.00 | 2.24 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 3.52 | 0.00 | 3.52 |
| Democratic 2028 presidential odds up or down this week? | 3.80 | 0.00 | 3.80 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 2.00 | 1.85 | 3.85 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.33 | 5.60 | 5.93 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 6.38 | 0.73 | 7.11 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 12.02 | -0.08 | 11.95 |
| Will Spider-Man die in Avengers: Doomsday? | 8.73 | 3.32 | 12.05 |