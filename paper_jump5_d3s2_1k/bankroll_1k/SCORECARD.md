# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $6.79 (pessimistic $2.84, optimistic $10.91).
- **Fill PnL** (marked to mid): $-19.79 on 9 fills, $196 traded.
- **Net:** $-13.00, pessimistic $-16.95. That is about $-44 per day (pessimistic $-57).
- **Hours with a positive net:** 5 of 8.

- **Open inventory now:** $100.63 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-51.40, pessimistic $-55.35. Inventory at liquidation $62.23 against $100.63 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -1.30% (pessimistic -1.69%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $6.79 (pessimistic $2.84, optimistic $10.91).
- **Fill PnL** (marked to mid): $-19.79 on 9 fills, $196 traded.
- **Net:** $-13.00, pessimistic $-16.95. That is about $-44 per day (pessimistic $-57).
- **Hours with a positive net:** 5 of 8.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/19 | 10 | 4 | 1.42 | -19.59 | -18.17 | -19.02 | -8.09 | 59 |
| 20261219/20 | 10 | 0 | 0.46 | 1.00 | 1.46 | 1.24 | +nan | 60 |
| 20261219/21 | 10 | 0 | 0.46 | 0.00 | 0.46 | 0.15 | +nan | 60 |
| 20261219/21 | 10 | 0 | 0.09 | -1.50 | -1.41 | -1.46 | +nan | 58 |
| 20261219/22 | 9 | 0 | 1.28 | -3.50 | -2.22 | -3.00 | +nan | 55 |
| 20261219/23 | 8 | 0 | 0.66 | 0.00 | 0.66 | 0.26 | +nan | 55 |
| 20261220/00 | 9 | 0 | 0.96 | 0.00 | 0.96 | 0.49 | +nan | 55 |
| 20261220/01 | 10 | 5 | 1.47 | 3.80 | 5.27 | 4.39 | -23.96 | 101 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.07 | -19.00 | -17.93 |
| Teyonah Parris as Monica Rambeau? | 0.58 | -3.59 | -3.01 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 0.01 | 0.00 | 0.01 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will "How to Fish" win Better With Friends at the 2026 Steam Awards? | 0.17 | 0.00 | 0.17 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 0.28 | 0.00 | 0.28 |
| Will the average Ornn H200 rental price in June 2027 be above $6.00? | 0.29 | 0.00 | 0.29 |
| Will the average Ornn H200 rental price in June 2027 be above $6.00? | 0.29 | 0.00 | 0.29 |
| Will Trump's approval rating be at least 38.0 on December 25, 2026? | 0.33 | 0.00 | 0.33 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.35 | 0.00 | 0.35 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 0.42 | 0.00 | 0.42 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.71 | 0.00 | 0.71 |
| Will India’s Unemployment Rate increase in December? | 0.96 | 0.00 | 0.96 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 1.43 | 0.00 | 1.43 |
| Democratic 2028 presidential odds 66-68% on December 25? | 0.16 | 2.80 | 2.96 |