# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 3 (2.1 h of data).
- **Reward:** $14.76 (pessimistic $7.61, optimistic $18.43).
- **Fill PnL** (marked to mid): $-8.05 on 14 fills, $161 traded.
- **Net:** $6.71, pessimistic $-0.44. That is about $78 per day (pessimistic $-5).
- **Hours with a positive net:** 2 of 3.

- **Open inventory now:** $102.92 across 4 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +0.67% (pessimistic -0.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (2.1 h of data).
- **Reward:** $14.76 (pessimistic $7.61, optimistic $18.43).
- **Fill PnL** (marked to mid): $-8.05 on 14 fills, $161 traded.
- **Net:** $6.71, pessimistic $-0.44. That is about $78 per day (pessimistic $-5).
- **Hours with a positive net:** 2 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 10 | 3 | 8.83 | 0.33 | 9.15 | 5.09 | +1.39 | 7 |
| 20261219/16 | 9 | 0 | 0.73 | -0.15 | 0.58 | 0.18 | +nan | 7 |
| 20261219/16 | 10 | 11 | 5.20 | -8.23 | -3.03 | -5.72 | -2.13 | 103 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.50 | -5.19 | -3.69 |
| Will the median home value in the US be less than $403,000 on December 31? | 1.06 | -1.76 | -0.70 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 0.82 | -1.49 | -0.67 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.07 | 0.00 | 0.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Teyonah Parris as Monica Rambeau? | 0.08 | 0.00 | 0.08 |
| Will "MECCHA CHAMELEON" win Defies Description at the 2026 Steam Awards? | 0.27 | 0.00 | 0.27 |
| Will the Bank of Korea increase the base rate by 25 bps at the February meeting? | 0.30 | 0.00 | 0.30 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.36 | 0.00 | 0.36 |
| Will the Ornn B200 Index be between $8.00 and $8.50 on December 31, 2026? | 0.37 | 0.00 | 0.37 |
| Will Tesla deliver between 500000 and 525000 vehicles in Q4 2026 | 0.66 | 0.00 | 0.66 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 1.37 | 0.00 | 1.37 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.31 | 0.00 | 2.31 |
| Will Spider-Man die in Avengers: Doomsday? | 4.45 | 0.39 | 4.84 |