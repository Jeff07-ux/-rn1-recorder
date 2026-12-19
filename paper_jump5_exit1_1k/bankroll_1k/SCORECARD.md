# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $23.60 (pessimistic $11.69, optimistic $29.35).
- **Fill PnL** (marked to mid): $-9.41 on 35 fills, $410 traded.
- **Net:** $14.19, pessimistic $2.28. That is about $111 per day (pessimistic $18).
- **Hours with a positive net:** 3 of 4.

- **Open inventory now:** $244.67 across 7 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +1.42% (pessimistic +0.23%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $23.60 (pessimistic $11.69, optimistic $29.35).
- **Fill PnL** (marked to mid): $-9.41 on 35 fills, $410 traded.
- **Net:** $14.19, pessimistic $2.28. That is about $111 per day (pessimistic $18).
- **Hours with a positive net:** 3 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 10 | 3 | 8.83 | 0.33 | 9.15 | 5.09 | +1.39 | 7 |
| 20261219/16 | 9 | 0 | 0.73 | -0.15 | 0.58 | 0.18 | +nan | 7 |
| 20261219/16 | 10 | 11 | 5.20 | -8.23 | -3.03 | -5.72 | -2.13 | 103 |
| 20261219/17 | 9 | 21 | 8.84 | -1.36 | 7.48 | 2.72 | -4.22 | 245 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.50 | -5.19 | -3.69 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 0.74 | -3.23 | -2.49 |
| Teyonah Parris as Monica Rambeau? | 0.88 | -2.50 | -1.62 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.07 | 0.00 | 0.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Will the median home value in the US be less than $403,000 on December 31? | 2.33 | -1.92 | 0.41 |
| Will Tesla deliver between 500000 and 525000 vehicles in Q4 2026 | 0.66 | 0.00 | 0.66 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 2.05 | -0.90 | 1.15 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 1.37 | 0.00 | 1.37 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.31 | 0.00 | 2.31 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 1.09 | 4.42 | 5.51 |
| Will Spider-Man die in Avengers: Doomsday? | 6.39 | -0.09 | 6.30 |