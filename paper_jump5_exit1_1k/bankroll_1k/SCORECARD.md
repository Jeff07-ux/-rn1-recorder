# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 11 (9.2 h of data).
- **Reward:** $61.39 (pessimistic $30.07, optimistic $79.11).
- **Fill PnL** (marked to mid): $-32.69 on 70 fills, $1,254 traded.
- **Net:** $28.70, pessimistic $-2.63. That is about $75 per day (pessimistic $-7).
- **Hours with a positive net:** 7 of 11.

- **Open inventory now:** $463.59 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-8.36, pessimistic $-39.69. Inventory at liquidation $426.53 against $463.59 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.87% (pessimistic -0.26%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 11 (9.2 h of data).
- **Reward:** $61.39 (pessimistic $30.07, optimistic $79.11).
- **Fill PnL** (marked to mid): $-32.69 on 70 fills, $1,254 traded.
- **Net:** $28.70, pessimistic $-2.63. That is about $75 per day (pessimistic $-7).
- **Hours with a positive net:** 7 of 11.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 10 | 3 | 8.83 | 0.33 | 9.15 | 5.09 | +1.39 | 7 |
| 20261219/16 | 9 | 0 | 0.73 | -0.15 | 0.58 | 0.18 | +nan | 7 |
| 20261219/16 | 10 | 11 | 5.20 | -8.23 | -3.03 | -5.72 | -2.13 | 103 |
| 20261219/17 | 9 | 21 | 8.84 | -1.36 | 7.48 | 2.72 | -4.22 | 245 |
| 20261219/18 | 8 | 12 | 6.15 | 7.24 | 13.39 | 9.92 | +0.08 | 345 |
| 20261219/19 | 8 | 12 | 4.39 | -27.21 | -22.82 | -25.55 | -3.84 | 351 |
| 20261219/20 | 10 | 3 | 7.87 | 14.13 | 22.00 | 18.27 | -2.62 | 353 |
| 20261219/21 | 10 | 3 | 6.49 | 2.58 | 9.07 | 5.58 | +0.41 | 395 |
| 20261219/21 | 8 | 2 | 2.71 | -11.80 | -9.08 | -10.51 | -8.85 | 464 |
| 20261219/22 | 9 | 2 | 6.49 | -11.44 | -4.94 | -7.75 | -12.10 | 475 |
| 20261219/23 | 5 | 1 | 3.69 | 3.20 | 6.89 | 5.13 | -1.50 | 464 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.74 | -20.00 | -18.26 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 0.74 | -6.85 | -6.11 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.50 | -5.19 | -3.69 |
| Will Trump's approval rating be at least 38.0 on December 25, 2026? | 2.47 | -4.80 | -2.33 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -3.23 | -1.56 |
| Teyonah Parris as Monica Rambeau? | 2.49 | -3.32 | -0.83 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 0.82 | 0.81 | 1.62 |
| Will the median home value in the US be less than $403,000 on December 31? | 3.38 | -1.42 | 1.95 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 2.98 | -0.60 | 2.38 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.19 | -0.08 | 6.11 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 5.23 | 1.23 | 6.46 |
| Democratic 2028 presidential odds up or down this week? | 7.41 | 0.00 | 7.41 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.36 | 7.59 | 9.95 |
| Will Spider-Man die in Avengers: Doomsday? | 10.08 | 3.17 | 13.24 |