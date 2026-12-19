# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $26.77 (pessimistic $12.44, optimistic $34.34).
- **Fill PnL** (marked to mid): $-10.98 on 35 fills, $604 traded.
- **Net:** $15.79, pessimistic $1.47. That is about $93 per day (pessimistic $9).
- **Hours with a positive net:** 3 of 5.

- **Open inventory now:** $471.45 across 9 tokens. Its marks are included in the fill PnL.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +1.58% (pessimistic +0.15%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $26.77 (pessimistic $12.44, optimistic $34.34).
- **Fill PnL** (marked to mid): $-10.98 on 35 fills, $604 traded.
- **Net:** $15.79, pessimistic $1.47. That is about $93 per day (pessimistic $9).
- **Hours with a positive net:** 3 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 10 | 3 | 4.79 | -10.50 | -5.71 | -8.57 | -2.88 | 147 |
| 20261219/15 | 9 | 4 | 8.05 | 3.55 | 11.60 | 7.64 | +1.52 | 225 |
| 20261219/16 | 8 | 0 | 0.61 | 6.27 | 6.87 | 6.55 | +nan | 231 |
| 20261219/16 | 9 | 12 | 4.53 | -6.65 | -2.11 | -4.52 | -2.75 | 263 |
| 20261219/17 | 9 | 16 | 8.79 | -3.64 | 5.15 | 0.37 | -5.46 | 471 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 1.77 | -9.36 | -7.59 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 0.74 | -5.50 | -4.76 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.22 | -6.69 | -4.47 |
| Teyonah Parris as Monica Rambeau? | 1.24 | -2.50 | -1.26 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will the Ornn H200 Index be between $5.00 and $5.50 on December 31, 2026? | 0.05 | 0.00 | 0.05 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.06 | 0.00 | 0.06 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.07 | 0.00 | 0.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.04 | 0.00 | 1.04 |
| Will the Ornn H100 Index be between $2.25 and $2.50 on December 31, 2026? | 1.24 | 0.00 | 1.24 |
| Will the Bank of Korea make no change to the base rate at the February meeting? | 1.37 | 0.00 | 1.37 |
| Will the median home value in the US be less than $403,000 on December 31? | 2.25 | -0.48 | 1.77 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 2.31 | 0.00 | 2.31 |
| Will Spider-Man die in Avengers: Doomsday? | 5.76 | 0.04 | 5.80 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 0.92 | 5.41 | 6.33 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |