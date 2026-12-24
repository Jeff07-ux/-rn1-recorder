# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 121 (103.7 h of data).
- **Reward:** $451.43 (pessimistic $205.54, optimistic $623.77).
- **Fill PnL** (marked to mid): $-451.82 on 855 fills, $14,883 traded.
- **Net:** $-0.38, pessimistic $-246.28. That is about $-0 per day (pessimistic $-57).
- **Hours with a positive net:** 65 of 121.

- **Open inventory now:** $827.08 across 37 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-80.58, pessimistic $-326.48. Inventory at liquidation $746.88 against $827.08 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.04% (pessimistic -24.63%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $88.73 (pessimistic $38.63, optimistic $123.76).
- **Fill PnL** (marked to mid): $-63.56 on 115 fills, $2,355 traded.
- **Net:** $25.17, pessimistic $-24.93. That is about $30 per day (pessimistic $-30).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/11 | 11 | 19 | 2.67 | -9.46 | -6.79 | -8.42 | -0.74 | 664 |
| 20261222/12 | 12 | 10 | 4.42 | -4.87 | -0.44 | -3.14 | +1.14 | 665 |
| 20261222/13 | 13 | 19 | 7.85 | -31.88 | -24.03 | -28.16 | +0.09 | 583 |
| 20261222/14 | 13 | 14 | 3.83 | 3.82 | 7.66 | 6.02 | -1.67 | 627 |
| 20261222/15 | 14 | 0 | 0.95 | 5.02 | 5.97 | 5.47 | +nan | 632 |
| 20261222/15 | 15 | 4 | 1.37 | -3.28 | -1.90 | -2.73 | -0.75 | 632 |
| 20261222/16 | 16 | 7 | 3.97 | -5.10 | -1.14 | -3.38 | -0.45 | 618 |
| 20261222/17 | 13 | 10 | 4.91 | -5.09 | -0.18 | -2.37 | -2.13 | 694 |
| 20261222/18 | 17 | 2 | 2.95 | -7.73 | -4.78 | -6.55 | -1.37 | 706 |
| 20261222/19 | 15 | 6 | 4.73 | -18.26 | -13.53 | -15.59 | -2.36 | 636 |
| 20261222/20 | 14 | 3 | 3.08 | 0.34 | 3.42 | 1.61 | -2.13 | 616 |
| 20261222/20 | 11 | 0 | 0.04 | -0.00 | 0.04 | 0.01 | +nan | 616 |
| 20261222/21 | 12 | 2 | 5.39 | 11.26 | 16.64 | 14.58 | +1.00 | 622 |
| 20261222/22 | 12 | 4 | 4.53 | -0.47 | 4.06 | 1.95 | +1.14 | 625 |
| 20261222/23 | 12 | 4 | 4.07 | -1.24 | 2.83 | 1.24 | -1.47 | 606 |
| 20261223/00 | 11 | 3 | 2.78 | -0.79 | 2.00 | 0.39 | +0.61 | 631 |
| 20261223/01 | 12 | 2 | 4.40 | -5.09 | -0.70 | -3.12 | -4.00 | 680 |
| 20261223/02 | 11 | 0 | 2.64 | -1.23 | 1.41 | -0.19 | +nan | 679 |
| 20261223/03 | 9 | 1 | 0.94 | 1.63 | 2.57 | 2.05 | +0.50 | 664 |
| 20261223/04 | 12 | 7 | 2.76 | -3.66 | -0.90 | -2.63 | -1.69 | 723 |
| 20261223/05 | 11 | 2 | 4.28 | -4.34 | -0.06 | -2.54 | -1.50 | 726 |
| 20261223/06 | 10 | 22 | 5.36 | -15.44 | -10.09 | -13.05 | -3.53 | 721 |
| 20261223/07 | 12 | 14 | 3.28 | -4.27 | -0.99 | -2.95 | +0.12 | 607 |
| 20261223/08 | 13 | 8 | 3.31 | 0.99 | 4.31 | 2.42 | -1.00 | 516 |
| 20261223/09 | 10 | 0 | 0.65 | 0.05 | 0.70 | 0.33 | +nan | 516 |
| 20261223/09 | 12 | 7 | 3.43 | -0.06 | 3.38 | 1.38 | -0.31 | 608 |
| 20261223/10 | 11 | 3 | 4.70 | -0.06 | 4.64 | 1.90 | -4.84 | 627 |
| 20261223/11 | 10 | 9 | 4.32 | -1.53 | 2.79 | 0.44 | +1.09 | 634 |
| 20261223/12 | 11 | 11 | 6.04 | -9.62 | -3.58 | -6.77 | -2.98 | 679 |
| 20261223/13 | 15 | 6 | 4.85 | 3.92 | 8.77 | 5.93 | -16.91 | 760 |
| 20261223/14 | 13 | 8 | 3.08 | -7.97 | -4.88 | -6.74 | -0.91 | 798 |
| 20261223/14 | 13 | 3 | 1.83 | 5.54 | 7.36 | 6.26 | -1.12 | 732 |
| 20261223/15 | 13 | 13 | 4.34 | -7.66 | -3.32 | -5.89 | -4.59 | 676 |
| 20261223/16 | 12 | 1 | 3.96 | -5.93 | -1.98 | -4.15 | -9.50 | 680 |
| 20261223/17 | 15 | 5 | 5.46 | 1.75 | 7.21 | 4.41 | -3.43 | 624 |
| 20261223/18 | 13 | 1 | 4.63 | -0.67 | 3.96 | 1.36 | -0.50 | 634 |
| 20261223/19 | 13 | 1 | 3.43 | -0.71 | 2.72 | 0.74 | -1.50 | 650 |
| 20261223/19 | 10 | 0 | 0.06 | 0.25 | 0.31 | 0.28 | +nan | 650 |
| 20261223/20 | 11 | 1 | 3.47 | -4.72 | -1.25 | -2.93 | +1.00 | 799 |
| 20261223/21 | 13 | 6 | 5.12 | -10.30 | -5.19 | -8.08 | -11.66 | 789 |
| 20261223/22 | 13 | 7 | 5.81 | 0.35 | 6.16 | 2.76 | -2.00 | 709 |
| 20261223/23 | 14 | 4 | 3.66 | 1.90 | 5.56 | 3.29 | -0.25 | 678 |
| 20261224/00 | 12 | 7 | 3.24 | -3.96 | -0.72 | -2.61 | -1.76 | 655 |
| 20261224/01 | 12 | 2 | 2.79 | -3.74 | -0.95 | -2.42 | -1.87 | 641 |
| 20261224/01 | 14 | 3 | 2.33 | -0.45 | 1.89 | 0.50 | -1.74 | 777 |
| 20261224/02 | 13 | 4 | 4.60 | -5.43 | -0.84 | -3.33 | -0.98 | 835 |
| 20261224/03 | 13 | 0 | 4.07 | -1.42 | 2.65 | 0.36 | +nan | 834 |
| 20261224/04 | 14 | 13 | 2.88 | -13.09 | -10.21 | -11.94 | +0.24 | 827 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.23 | -36.88 | -28.65 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.73 | -32.00 | -26.27 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 9.79 | -30.93 | -21.14 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.78 | -21.16 | -19.38 |
| Will Trump veto the chip export bill? | 7.94 | -25.76 | -17.81 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 4.44 | -20.95 | -16.51 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.76 | -20.32 | -15.56 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 5.81 | 1.09 | 6.90 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 21.60 | -12.08 | 9.52 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will the median home value in the US be less than $403,000 on December 31? | 14.00 | 1.41 | 15.40 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 20.84 | -2.49 | 18.35 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 14.27 | 8.70 | 22.97 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 12.49 | 16.58 | 29.07 |