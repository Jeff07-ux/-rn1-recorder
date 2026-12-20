# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $58.25 (pessimistic $27.99, optimistic $79.95).
- **Fill PnL** (marked to mid): $-11.26 on 57 fills, $1,062 traded.
- **Net:** $46.99, pessimistic $16.72. That is about $101 per day (pessimistic $36).
- **Hours with a positive net:** 9 of 13.

- **Open inventory now:** $668.12 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $3.91, pessimistic $-26.36. Inventory at liquidation $625.04 against $668.12 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +4.70% (pessimistic +1.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 13 (11.2 h of data).
- **Reward:** $58.25 (pessimistic $27.99, optimistic $79.95).
- **Fill PnL** (marked to mid): $-11.26 on 57 fills, $1,062 traded.
- **Net:** $46.99, pessimistic $16.72. That is about $101 per day (pessimistic $36).
- **Hours with a positive net:** 9 of 13.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 10 | 3 | 4.79 | -10.50 | -5.71 | -8.57 | -2.88 | 147 |
| 20261219/15 | 9 | 4 | 8.05 | 3.55 | 11.60 | 7.64 | +1.52 | 225 |
| 20261219/16 | 8 | 0 | 0.61 | 6.27 | 6.87 | 6.55 | +nan | 231 |
| 20261219/16 | 9 | 12 | 4.53 | -6.65 | -2.11 | -4.52 | -2.75 | 263 |
| 20261219/17 | 9 | 16 | 8.79 | -3.64 | 5.15 | 0.37 | -5.46 | 471 |
| 20261219/18 | 6 | 8 | 4.61 | 6.77 | 11.38 | 8.83 | +0.54 | 655 |
| 20261219/19 | 7 | 4 | 2.86 | -22.25 | -19.39 | -21.07 | -1.23 | 665 |
| 20261219/20 | 7 | 0 | 7.29 | 18.31 | 25.61 | 22.13 | +nan | 683 |
| 20261219/21 | 7 | 3 | 5.17 | 2.73 | 7.89 | 5.15 | +0.41 | 725 |
| 20261219/21 | 4 | 1 | 2.27 | -2.11 | 0.16 | -1.01 | -0.50 | 724 |
| 20261219/22 | 4 | 6 | 3.05 | 2.98 | 6.03 | 4.64 | -17.60 | 675 |
| 20261219/23 | 4 | 0 | 3.32 | -6.72 | -3.40 | -4.93 | +nan | 668 |
| 20261220/00 | 3 | 0 | 2.91 | 0.00 | 2.91 | 1.52 | +nan | 668 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 3.73 | -16.08 | -12.35 |
| Teyonah Parris as Monica Rambeau? | 2.26 | -12.56 | -10.29 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.22 | -6.69 | -4.47 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -5.50 | -3.83 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will the Ornn H200 Index be between $5.00 and $5.50 on December 31, 2026? | 0.05 | 0.00 | 0.05 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 2.66 | -0.60 | 2.06 |
| Will the median home value in the US be less than $403,000 on December 31? | 3.28 | -0.90 | 2.38 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 3.17 | 0.00 | 3.17 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.15 | -0.08 | 6.07 |
| Democratic 2028 presidential odds up or down this week? | 8.82 | 0.00 | 8.82 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Will Spider-Man die in Avengers: Doomsday? | 8.73 | 3.32 | 12.05 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.10 | 18.02 | 20.12 |