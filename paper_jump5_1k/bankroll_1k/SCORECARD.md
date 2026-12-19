# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $17.98 (pessimistic $8.43, optimistic $23.53).
- **Fill PnL** (marked to mid): $-7.33 on 19 fills, $383 traded.
- **Net:** $10.65, pessimistic $1.10. That is about $83 per day (pessimistic $9).
- **Hours with a positive net:** 2 of 4.

- **Open inventory now:** $263.35 across 6 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +1.06% (pessimistic +0.11%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 4 (3.1 h of data).
- **Reward:** $17.98 (pessimistic $8.43, optimistic $23.53).
- **Fill PnL** (marked to mid): $-7.33 on 19 fills, $383 traded.
- **Net:** $10.65, pessimistic $1.10. That is about $83 per day (pessimistic $9).
- **Hours with a positive net:** 2 of 4.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 10 | 3 | 4.79 | -10.50 | -5.71 | -8.57 | -2.88 | 147 |
| 20261219/15 | 9 | 4 | 8.05 | 3.55 | 11.60 | 7.64 | +1.52 | 225 |
| 20261219/16 | 8 | 0 | 0.61 | 6.27 | 6.87 | 6.55 | +nan | 231 |
| 20261219/16 | 9 | 12 | 4.53 | -6.65 | -2.11 | -4.52 | -2.75 | 263 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 1.00 | -7.44 | -6.44 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.22 | -6.69 | -4.47 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 0.75 | -1.49 | -0.74 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will the Ornn H200 Index be between $5.00 and $5.50 on December 31, 2026? | 0.05 | 0.00 | 0.05 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.07 | 0.00 | 0.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.08 | 0.00 | 0.08 |
| Teyonah Parris as Monica Rambeau? | 0.46 | 0.00 | 0.46 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.47 | 0.00 | 0.47 |
| Will Tesla deliver between 500000 and 525000 vehicles in Q4 2026 | 0.66 | 0.00 | 0.66 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 1.37 | 0.00 | 1.37 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.31 | 0.00 | 2.31 |
| Will Spider-Man die in Avengers: Doomsday? | 3.83 | -0.09 | 3.74 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |