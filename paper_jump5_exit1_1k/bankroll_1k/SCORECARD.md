# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $42.01 (pessimistic $20.17, optimistic $52.22).
- **Fill PnL** (marked to mid): $-15.25 on 62 fills, $1,040 traded.
- **Net:** $26.76, pessimistic $4.93. That is about $106 per day (pessimistic $19).
- **Hours with a positive net:** 5 of 7.

- **Open inventory now:** $352.78 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-6.83, pessimistic $-28.66. Inventory at liquidation $319.19 against $352.78 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +2.68% (pessimistic +0.49%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.1 h of data).
- **Reward:** $42.01 (pessimistic $20.17, optimistic $52.22).
- **Fill PnL** (marked to mid): $-15.25 on 62 fills, $1,040 traded.
- **Net:** $26.76, pessimistic $4.93. That is about $106 per day (pessimistic $19).
- **Hours with a positive net:** 5 of 7.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.65 | -15.00 | -14.35 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.50 | -5.19 | -3.69 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.53 | -3.23 | -1.70 |
| Teyonah Parris as Monica Rambeau? | 2.49 | -3.32 | -0.83 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.07 | 0.00 | 0.07 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 1.37 | 0.00 | 1.37 |
| Democratic 2028 presidential odds up or down this week? | 1.85 | 0.00 | 1.85 |
| Will the median home value in the US be less than $403,000 on December 31? | 3.38 | -1.42 | 1.95 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 2.98 | -0.60 | 2.38 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 2.85 | 0.00 | 2.85 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 4.39 | 0.98 | 5.37 |
| Will Spider-Man die in Avengers: Doomsday? | 9.19 | 1.14 | 10.32 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 1.77 | 11.40 | 13.17 |