# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 18 (15.2 h of data).
- **Reward:** $82.80 (pessimistic $40.16, optimistic $112.66).
- **Fill PnL** (marked to mid): $-24.34 on 106 fills, $1,808 traded.
- **Net:** $58.46, pessimistic $15.82. That is about $92 per day (pessimistic $25).
- **Hours with a positive net:** 13 of 18.

- **Open inventory now:** $449.91 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $31.03, pessimistic $-11.61. Inventory at liquidation $422.48 against $449.91 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +5.85% (pessimistic +1.58%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 18 (15.2 h of data).
- **Reward:** $82.80 (pessimistic $40.16, optimistic $112.66).
- **Fill PnL** (marked to mid): $-24.34 on 106 fills, $1,808 traded.
- **Net:** $58.46, pessimistic $15.82. That is about $92 per day (pessimistic $25).
- **Hours with a positive net:** 13 of 18.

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
| 20261220/00 | 5 | 3 | 4.03 | 0.19 | 4.22 | 2.31 | +0.50 | 434 |
| 20261220/01 | 7 | 1 | 6.03 | 2.54 | 8.57 | 5.49 | +4.50 | 444 |
| 20261220/02 | 5 | 1 | 2.26 | -5.37 | -3.11 | -4.35 | -9.50 | 420 |
| 20261220/02 | 5 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 420 |
| 20261220/03 | 6 | 1 | 1.96 | -1.40 | 0.56 | -0.51 | -4.00 | 447 |
| 20261220/04 | 9 | 15 | 1.98 | 9.31 | 11.29 | 10.15 | -2.48 | 515 |
| 20261220/05 | 9 | 15 | 5.15 | 3.08 | 8.22 | 5.35 | +0.24 | 450 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 3.21 | -19.00 | -15.79 |
| Will PPI YoY be 5.2% or less in December? | 2.22 | -11.94 | -9.73 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 0.74 | -6.85 | -6.11 |
| Will Trump's approval rating be at least 38.0 on December 25, 2026? | 5.58 | -9.65 | -4.07 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.50 | -5.19 | -3.69 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.82 | -2.40 | -1.58 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -3.23 | -1.56 |
| Teyonah Parris as Monica Rambeau? | 2.49 | -3.32 | -0.83 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.67 | 0.00 | 1.67 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.19 | -0.08 | 6.11 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 5.23 | 1.23 | 6.46 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will the median home value in the US be less than $403,000 on December 31? | 4.33 | 7.41 | 11.74 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will Spider-Man die in Avengers: Doomsday? | 10.08 | 3.17 | 13.24 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 4.06 | 15.58 | 19.63 |