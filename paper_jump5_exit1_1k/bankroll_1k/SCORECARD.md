# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 22 (18.3 h of data).
- **Reward:** $96.70 (pessimistic $46.23, optimistic $131.23).
- **Fill PnL** (marked to mid): $-49.96 on 140 fills, $2,304 traded.
- **Net:** $46.73, pessimistic $-3.73. That is about $61 per day (pessimistic $-5).
- **Hours with a positive net:** 13 of 22.

- **Open inventory now:** $570.91 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $24.13, pessimistic $-26.33. Inventory at liquidation $548.31 against $570.91 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +4.67% (pessimistic -0.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 22 (18.3 h of data).
- **Reward:** $96.70 (pessimistic $46.23, optimistic $131.23).
- **Fill PnL** (marked to mid): $-49.96 on 140 fills, $2,304 traded.
- **Net:** $46.73, pessimistic $-3.73. That is about $61 per day (pessimistic $-5).
- **Hours with a positive net:** 13 of 22.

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
| 20261220/06 | 8 | 24 | 5.34 | -14.02 | -8.68 | -11.56 | -2.19 | 544 |
| 20261220/07 | 8 | 0 | 4.72 | -4.92 | -0.20 | -3.01 | +nan | 539 |
| 20261220/08 | 6 | 7 | 1.60 | -4.08 | -2.48 | -3.39 | -4.42 | 549 |
| 20261220/08 | 8 | 3 | 2.24 | -2.60 | -0.37 | -1.58 | -1.68 | 571 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 4.31 | -19.00 | -14.69 |
| Will PPI YoY be 5.2% or less in December? | 2.84 | -14.30 | -11.46 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 0.74 | -6.85 | -6.11 |
| Will Trump's approval rating be at least 38.0 on December 25, 2026? | 5.95 | -10.41 | -4.46 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.50 | -5.19 | -3.69 |
| Will India’s Unemployment Rate increase in December? | 1.61 | -4.02 | -2.41 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 0.82 | -2.40 | -1.58 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -3.23 | -1.56 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.67 | 0.00 | 1.67 |
| Will Spider-Man die in Avengers: Doomsday? | 10.49 | -4.51 | 5.98 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.19 | -0.08 | 6.11 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 5.23 | 1.23 | 6.46 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will the median home value in the US be less than $403,000 on December 31? | 7.47 | 4.39 | 11.86 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 5.72 | 10.28 | 16.01 |