# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 77 (66.6 h of data).
- **Reward:** $296.95 (pessimistic $135.52, optimistic $404.63).
- **Fill PnL** (marked to mid): $-331.49 on 639 fills, $10,867 traded.
- **Net:** $-34.54, pessimistic $-195.97. That is about $-12 per day (pessimistic $-71).
- **Hours with a positive net:** 41 of 77.

- **Open inventory now:** $627.42 across 33 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-65.71, pessimistic $-227.14. Inventory at liquidation $596.25 against $627.42 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -3.45% (pessimistic -19.60%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.4 h of data).
- **Reward:** $81.72 (pessimistic $34.67, optimistic $116.17).
- **Fill PnL** (marked to mid): $-119.06 on 285 fills, $4,956 traded.
- **Net:** $-37.34, pessimistic $-84.39. That is about $-42 per day (pessimistic $-95).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261221/19 | 13 | 22 | 4.36 | -1.56 | 2.80 | 0.33 | -2.13 | 551 |
| 20261221/20 | 11 | 28 | 6.30 | -4.64 | 1.66 | -1.92 | -0.81 | 530 |
| 20261221/23 | 12 | 11 | 4.19 | -21.89 | -17.70 | -20.29 | -1.02 | 507 |
| 20261222/00 | 11 | 16 | 2.48 | 4.97 | 7.44 | 5.96 | +0.62 | 532 |
| 20261222/01 | 12 | 10 | 3.24 | -7.49 | -4.25 | -6.17 | -1.03 | 595 |
| 20261222/02 | 12 | 8 | 2.70 | -0.22 | 2.48 | 0.86 | +0.80 | 619 |
| 20261222/03 | 13 | 10 | 3.76 | 0.78 | 4.53 | 2.39 | -0.25 | 554 |
| 20261222/04 | 13 | 11 | 2.23 | -4.72 | -2.49 | -3.79 | -1.41 | 673 |
| 20261222/04 | 10 | 6 | 1.48 | -3.51 | -2.02 | -2.91 | -0.04 | 692 |
| 20261222/05 | 13 | 25 | 4.66 | 2.68 | 7.35 | 4.63 | -0.10 | 614 |
| 20261222/06 | 11 | 14 | 5.90 | 2.87 | 8.77 | 5.60 | -0.65 | 696 |
| 20261222/07 | 13 | 5 | 3.76 | -6.45 | -2.69 | -4.81 | -2.78 | 688 |
| 20261222/08 | 14 | 14 | 2.73 | -2.77 | -0.04 | -1.72 | -1.97 | 606 |
| 20261222/09 | 12 | 13 | 2.05 | 2.29 | 4.33 | 3.01 | -0.70 | 682 |
| 20261222/10 | 11 | 1 | 0.43 | -1.23 | -0.80 | -1.07 | +0.65 | 654 |
| 20261222/10 | 13 | 10 | 2.42 | -2.01 | 0.41 | -1.12 | +0.58 | 690 |
| 20261222/11 | 11 | 19 | 2.67 | -9.46 | -6.79 | -8.42 | -0.74 | 664 |
| 20261222/12 | 12 | 10 | 4.42 | -4.87 | -0.44 | -3.14 | +1.14 | 665 |
| 20261222/13 | 13 | 19 | 7.85 | -31.88 | -24.03 | -28.16 | +0.09 | 583 |
| 20261222/14 | 13 | 14 | 3.83 | 3.82 | 7.66 | 6.02 | -1.67 | 627 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.23 | -36.88 | -28.65 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.73 | -32.00 | -26.27 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 9.79 | -30.93 | -21.14 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.78 | -21.16 | -19.38 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.76 | -20.32 | -15.56 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 4.09 | -15.42 | -11.33 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.03 | -12.57 | -10.54 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.34 | 0.00 | 5.34 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 14.74 | -9.32 | 5.42 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.19 | -0.08 | 6.11 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 5.81 | 1.25 | 7.06 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will the median home value in the US be less than $403,000 on December 31? | 8.55 | 4.69 | 13.24 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 6.52 | 10.05 | 16.57 |