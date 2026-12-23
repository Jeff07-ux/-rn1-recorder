# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 110 (94.6 h of data).
- **Reward:** $241.06 (pessimistic $109.13, optimistic $348.62).
- **Fill PnL** (marked to mid): $-166.39 on 471 fills, $8,660 traded.
- **Net:** $74.67, pessimistic $-57.26. That is about $19 per day (pessimistic $-15).
- **Hours with a positive net:** 64 of 110.

- **Open inventory now:** $745.15 across 26 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $54.13, pessimistic $-77.80. Inventory at liquidation $724.61 against $745.15 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.47% (pessimistic -5.73%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $42.03 (pessimistic $18.51, optimistic $64.34).
- **Fill PnL** (marked to mid): $-62.87 on 102 fills, $1,868 traded.
- **Net:** $-20.84, pessimistic $-44.36. That is about $-24 per day (pessimistic $-51).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/01 | 6 | 2 | 1.03 | 0.73 | 1.75 | 1.14 | -1.45 | 809 |
| 20261222/02 | 8 | 1 | 1.21 | 2.35 | 3.56 | 2.85 | +0.30 | 786 |
| 20261222/03 | 7 | 2 | 2.08 | -9.16 | -7.08 | -8.27 | +0.66 | 796 |
| 20261222/04 | 6 | 0 | 1.66 | -0.76 | 0.90 | -0.28 | +nan | 795 |
| 20261222/04 | 5 | 1 | 1.03 | 6.28 | 7.30 | 6.70 | -1.50 | 792 |
| 20261222/05 | 6 | 12 | 2.73 | -1.02 | 1.72 | 0.10 | -1.98 | 797 |
| 20261222/06 | 5 | 11 | 2.06 | 0.94 | 3.00 | 1.79 | -0.50 | 917 |
| 20261222/07 | 6 | 0 | 0.56 | -0.99 | -0.43 | -0.78 | +nan | 916 |
| 20261222/08 | 7 | 1 | 0.77 | -1.97 | -1.20 | -1.70 | -0.90 | 927 |
| 20261222/09 | 9 | 8 | 0.97 | 3.53 | 4.50 | 3.87 | +0.91 | 880 |
| 20261222/10 | 7 | 0 | 0.16 | -0.20 | -0.04 | -0.14 | +nan | 879 |
| 20261222/10 | 8 | 6 | 1.51 | -6.25 | -4.74 | -5.65 | +0.12 | 914 |
| 20261222/11 | 6 | 5 | 1.01 | -8.97 | -7.96 | -8.61 | -1.85 | 915 |
| 20261222/12 | 5 | 3 | 1.17 | -1.56 | -0.38 | -1.15 | +1.18 | 954 |
| 20261222/13 | 7 | 4 | 0.69 | -0.36 | 0.33 | -0.10 | -1.42 | 935 |
| 20261222/14 | 7 | 11 | 1.76 | 12.90 | 14.66 | 13.56 | +0.76 | 896 |
| 20261222/15 | 9 | 0 | 2.87 | -1.05 | 1.83 | 0.28 | +nan | 895 |
| 20261222/15 | 11 | 3 | 1.18 | -3.20 | -2.02 | -2.75 | -5.90 | 982 |
| 20261222/16 | 10 | 5 | 1.89 | 15.24 | 17.13 | 15.94 | -0.11 | 921 |
| 20261222/17 | 7 | 10 | 2.20 | -22.92 | -20.72 | -22.08 | -1.09 | 891 |
| 20261222/18 | 8 | 0 | 2.39 | -15.36 | -12.97 | -14.55 | +nan | 876 |
| 20261222/19 | 9 | 7 | 3.47 | -5.53 | -2.06 | -4.21 | -2.42 | 838 |
| 20261222/20 | 5 | 6 | 2.10 | -1.20 | 0.90 | -0.40 | +0.74 | 827 |
| 20261222/20 | 5 | 0 | 0.02 | 0.47 | 0.49 | 0.48 | +nan | 828 |
| 20261222/21 | 5 | 9 | 1.86 | -8.35 | -6.48 | -7.47 | -0.44 | 871 |
| 20261222/22 | 9 | 4 | 1.05 | -2.89 | -1.83 | -2.45 | -4.15 | 849 |
| 20261222/23 | 9 | 10 | 1.29 | -6.04 | -4.76 | -5.54 | -0.87 | 815 |
| 20261223/00 | 8 | 1 | 0.73 | 1.36 | 2.09 | 1.63 | +1.65 | 892 |
| 20261223/01 | 6 | 2 | 0.58 | 1.69 | 2.27 | 1.87 | +0.40 | 807 |
| 20261223/02 | 7 | 3 | 0.94 | -4.66 | -3.72 | -4.29 | -2.43 | 811 |
| 20261223/03 | 4 | 0 | 0.29 | -1.04 | -0.75 | -0.92 | +nan | 810 |
| 20261223/04 | 6 | 2 | 0.52 | 1.77 | 2.29 | 1.98 | +1.39 | 856 |
| 20261223/05 | 7 | 1 | 1.30 | -2.41 | -1.11 | -1.92 | -2.10 | 774 |
| 20261223/06 | 9 | 5 | 2.46 | -6.96 | -4.50 | -6.06 | -1.34 | 770 |
| 20261223/07 | 6 | 4 | 1.19 | -2.13 | -0.95 | -1.69 | -0.74 | 742 |
| 20261223/08 | 6 | 5 | 2.27 | 0.58 | 2.85 | 1.63 | +0.65 | 795 |
| 20261223/09 | 5 | 0 | 0.56 | 0.95 | 1.51 | 1.22 | +nan | 796 |
| 20261223/09 | 7 | 5 | 2.07 | 2.36 | 4.43 | 3.23 | -0.00 | 746 |
| 20261223/10 | 8 | 6 | 2.81 | -3.79 | -0.97 | -2.55 | -1.73 | 766 |
| 20261223/11 | 6 | 9 | 3.62 | 0.96 | 4.59 | 2.73 | +0.80 | 794 |
| 20261223/12 | 8 | 2 | 2.07 | 0.61 | 2.68 | 1.52 | -2.20 | 786 |
| 20261223/13 | 10 | 3 | 2.67 | -16.85 | -14.18 | -15.82 | -3.76 | 819 |
| 20261223/14 | 9 | 0 | 0.88 | 0.95 | 1.83 | 1.29 | +nan | 820 |
| 20261223/14 | 10 | 12 | 1.19 | -11.39 | -10.20 | -10.75 | -0.55 | 776 |
| 20261223/15 | 10 | 5 | 2.75 | -17.21 | -14.46 | -16.01 | -0.28 | 807 |
| 20261223/16 | 8 | 6 | 2.11 | -0.06 | 2.05 | 1.01 | -7.30 | 794 |
| 20261223/17 | 9 | 4 | 2.89 | 7.70 | 10.59 | 9.02 | -2.59 | 758 |
| 20261223/18 | 10 | 4 | 3.91 | 1.99 | 5.91 | 3.99 | +1.31 | 745 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.00 | -50.98 | -33.98 |
| Will Trump veto the chip export bill? | 7.30 | -27.00 | -19.70 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.97 | -21.21 | -16.24 |
| Teyonah Parris as Monica Rambeau? | 2.26 | -12.56 | -10.29 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 3.19 | -9.14 | -5.95 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -5.50 | -3.83 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 7.76 | -10.51 | -2.75 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.15 | -0.08 | 6.07 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 11.64 | -5.28 | 6.36 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 8.49 | 16.58 | 25.07 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 17.08 | 16.33 | 33.41 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 12.24 | 28.92 | 41.16 |