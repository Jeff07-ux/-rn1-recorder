# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 13 (11.1 h of data).
- **Reward:** $12.69 (pessimistic $5.19, optimistic $20.70).
- **Fill PnL** (marked to mid): $-40.10 on 26 fills, $491 traded.
- **Net:** $-27.41, pessimistic $-34.91. That is about $-59 per day (pessimistic $-75).
- **Hours with a positive net:** 7 of 13.

- **Open inventory now:** $143.05 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-65.24, pessimistic $-72.74. Inventory at liquidation $105.22 against $143.05 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.74% (pessimistic -3.49%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 13 (11.1 h of data).
- **Reward:** $12.69 (pessimistic $5.19, optimistic $20.70).
- **Fill PnL** (marked to mid): $-40.10 on 26 fills, $491 traded.
- **Net:** $-27.41, pessimistic $-34.91. That is about $-59 per day (pessimistic $-75).
- **Hours with a positive net:** 7 of 13.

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
| 20261220/02 | 8 | 1 | 0.77 | -8.50 | -7.73 | -8.23 | -8.50 | 114 |
| 20261220/02 | 9 | 0 | 0.01 | -7.22 | -7.22 | -7.22 | +nan | 107 |
| 20261220/03 | 9 | 2 | 1.97 | 0.66 | 2.63 | 1.45 | -2.10 | 146 |
| 20261220/04 | 11 | 10 | 1.87 | -5.54 | -3.67 | -4.77 | -3.72 | 185 |
| 20261220/05 | 11 | 4 | 1.28 | 0.30 | 1.58 | 0.81 | +0.83 | 143 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 1.74 | -19.00 | -17.26 |
| Will Trump's approval rating be at least 38.0 on December 25, 2026? | 0.80 | -8.34 | -7.54 |
| Will PPI YoY be 5.2% or less in December? | 0.12 | -7.60 | -7.48 |
| Teyonah Parris as Monica Rambeau? | 0.58 | -3.59 | -3.01 |
| Democratic 2028 presidential odds 66-68% on December 25? | 0.16 | -2.73 | -2.57 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 0.01 | 0.00 | 0.01 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 0.01 | 0.00 | 0.01 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 0.02 | 0.00 | 0.02 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.66 | 0.00 | 0.66 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.71 | 0.00 | 0.71 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 0.75 | 0.00 | 0.75 |
| Will Canada's monthly inflation be -0.4% or higher in December? | 0.88 | 0.00 | 0.88 |
| Will India’s Unemployment Rate increase in December? | 0.96 | 0.00 | 0.96 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.27 | 0.80 | 1.07 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 0.99 | 0.36 | 1.35 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 1.43 | 0.00 | 1.43 |