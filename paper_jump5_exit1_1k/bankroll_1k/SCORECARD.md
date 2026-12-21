# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 57 (48.7 h of data).
- **Reward:** $225.49 (pessimistic $104.97, optimistic $302.58).
- **Fill PnL** (marked to mid): $-246.21 on 373 fills, $6,188 traded.
- **Net:** $-20.72, pessimistic $-141.24. That is about $-10 per day (pessimistic $-70).
- **Hours with a positive net:** 31 of 57.

- **Open inventory now:** $659.59 across 27 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-53.39, pessimistic $-173.91. Inventory at liquidation $626.92 against $659.59 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.07% (pessimistic -14.12%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $72.39 (pessimistic $32.71, optimistic $102.44).
- **Fill PnL** (marked to mid): $-120.51 on 141 fills, $2,810 traded.
- **Net:** $-48.12, pessimistic $-87.79. That is about $-57 per day (pessimistic $-104).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261220/09 | 9 | 8 | 8.71 | -12.98 | -4.27 | -9.16 | +1.05 | 644 |
| 20261220/10 | 9 | 1 | 9.25 | 1.10 | 10.34 | 5.49 | +0.35 | 645 |
| 20261220/11 | 10 | 11 | 7.62 | 10.21 | 17.84 | 13.51 | -4.65 | 711 |
| 20261220/12 | 9 | 24 | 6.19 | -23.08 | -16.88 | -20.24 | -5.86 | 760 |
| 20261220/13 | 9 | 14 | 2.95 | -8.92 | -5.97 | -7.57 | +0.55 | 689 |
| 20261220/17 | 5 | 0 | 0.19 | 1.75 | 1.93 | 1.81 | +nan | 691 |
| 20261220/18 | 5 | 7 | 3.56 | -3.58 | -0.01 | -1.89 | -6.92 | 658 |
| 20261220/19 | 5 | 4 | 5.13 | 17.38 | 22.51 | 19.55 | -2.55 | 618 |
| 20261220/20 | 6 | 2 | 7.05 | -31.77 | -24.71 | -27.82 | -0.50 | 645 |
| 20261220/21 | 5 | 6 | 2.11 | -4.41 | -2.30 | -3.55 | -0.44 | 614 |
| 20261220/22 | 7 | 15 | 3.63 | -21.44 | -17.81 | -19.87 | -0.99 | 540 |
| 20261220/23 | 6 | 0 | 1.52 | -0.23 | 1.29 | 0.47 | +nan | 539 |
| 20261220/23 | 6 | 4 | 3.96 | -11.39 | -7.43 | -9.32 | -8.88 | 601 |
| 20261221/00 | 5 | 3 | 3.81 | 5.31 | 9.13 | 7.10 | -2.50 | 566 |
| 20261221/01 | 6 | 8 | 5.11 | -1.17 | 3.94 | 0.94 | -0.99 | 575 |
| 20261221/02 | 8 | 4 | 2.83 | -8.12 | -5.29 | -7.02 | -0.81 | 587 |
| 20261221/03 | 8 | 14 | 3.35 | -7.86 | -4.50 | -6.32 | -3.35 | 548 |
| 20261221/04 | 6 | 7 | 2.68 | -17.59 | -14.90 | -16.17 | -5.10 | 614 |
| 20261221/04 | 6 | 2 | 1.24 | 1.38 | 2.62 | 1.95 | -1.00 | 661 |
| 20261221/05 | 9 | 7 | 5.30 | 8.93 | 14.23 | 11.38 | -2.70 | 637 |
| 20261221/06 | 11 | 16 | 5.19 | -30.79 | -25.61 | -28.31 | -5.01 | 695 |
| 20261221/07 | 8 | 18 | 4.42 | 3.82 | 8.24 | 6.04 | -3.14 | 598 |
| 20261221/08 | 8 | 15 | 3.87 | -9.70 | -5.83 | -7.74 | -1.85 | 582 |
| 20261221/09 | 8 | 4 | 3.93 | 1.72 | 5.65 | 3.65 | +1.05 | 550 |
| 20261221/10 | 5 | 0 | 0.28 | 0.02 | 0.30 | 0.14 | +nan | 550 |
| 20261221/10 | 6 | 2 | 2.36 | -2.08 | 0.29 | -0.99 | +0.00 | 586 |
| 20261221/11 | 8 | 3 | 2.08 | 0.95 | 3.02 | 1.87 | -3.90 | 566 |
| 20261221/12 | 7 | 0 | 2.41 | -4.77 | -2.37 | -3.71 | +nan | 562 |
| 20261221/13 | 5 | 5 | 1.80 | -5.82 | -4.02 | -5.07 | -0.93 | 615 |
| 20261221/14 | 7 | 8 | 3.52 | -7.86 | -4.35 | -6.49 | -2.10 | 610 |
| 20261221/15 | 7 | 2 | 2.47 | -1.47 | 1.00 | -0.55 | -9.32 | 628 |
| 20261221/15 | 8 | 2 | 1.39 | 1.25 | 2.64 | 1.77 | -0.15 | 599 |
| 20261221/16 | 10 | 15 | 4.01 | -0.93 | 3.09 | 0.71 | -2.47 | 599 |
| 20261221/17 | 11 | 0 | 2.71 | 0.84 | 3.55 | 1.97 | +nan | 600 |
| 20261221/18 | 10 | 2 | 2.15 | -34.95 | -32.80 | -34.12 | +0.44 | 660 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.73 | -32.00 | -26.27 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.23 | -31.28 | -23.05 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.78 | -21.16 | -19.38 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.90 | -18.47 | -16.57 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.76 | -20.32 | -15.56 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.03 | -12.57 | -10.54 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.79 | -13.46 | -7.67 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.19 | -0.08 | 6.11 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 5.81 | 1.24 | 7.05 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 8.58 | 0.27 | 8.85 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 9.48 | 1.43 | 10.90 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will the median home value in the US be less than $403,000 on December 31? | 8.55 | 4.69 | 13.24 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 6.52 | 10.05 | 16.57 |