# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 9 (7.2 h of data).
- **Reward:** $51.21 (pessimistic $24.46, optimistic $63.60).
- **Fill PnL** (marked to mid): $-24.46 on 67 fills, $1,161 traded.
- **Net:** $26.75, pessimistic $0.00. That is about $90 per day (pessimistic $0).
- **Hours with a positive net:** 6 of 9.

- **Open inventory now:** $464.37 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-3.48, pessimistic $-30.23. Inventory at liquidation $434.14 against $464.37 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.67% (pessimistic +0.00%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 9 (7.2 h of data).
- **Reward:** $51.21 (pessimistic $24.46, optimistic $63.60).
- **Fill PnL** (marked to mid): $-24.46 on 67 fills, $1,161 traded.
- **Net:** $26.75, pessimistic $0.00. That is about $90 per day (pessimistic $0).
- **Hours with a positive net:** 6 of 9.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.11 | -16.50 | -15.39 |
| Will Trump's approval rating be at least 38.0 on December 25, 2026? | 0.47 | -9.00 | -8.53 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.50 | -5.19 | -3.69 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -3.23 | -1.56 |
| Teyonah Parris as Monica Rambeau? | 2.49 | -3.32 | -0.83 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 0.82 | 0.81 | 1.62 |
| Will the median home value in the US be less than $403,000 on December 31? | 3.38 | -1.42 | 1.95 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 2.98 | -0.60 | 2.38 |
| Democratic 2028 presidential odds up or down this week? | 3.80 | 0.00 | 3.80 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 4.74 | 0.73 | 5.47 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.19 | -0.08 | 6.11 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.19 | 10.18 | 12.37 |
| Will Spider-Man die in Avengers: Doomsday? | 10.08 | 3.17 | 13.24 |