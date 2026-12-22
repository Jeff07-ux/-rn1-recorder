# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 88 (75.7 h of data).
- **Reward:** $201.95 (pessimistic $91.93, optimistic $288.96).
- **Fill PnL** (marked to mid): $-114.75 on 382 fills, $7,336 traded.
- **Net:** $87.20, pessimistic $-22.82. That is about $28 per day (pessimistic $-7).
- **Hours with a positive net:** 52 of 88.

- **Open inventory now:** $848.72 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $65.19, pessimistic $-44.83. Inventory at liquidation $826.71 against $848.72 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +8.72% (pessimistic -2.28%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $37.20 (pessimistic $14.51, optimistic $57.69).
- **Fill PnL** (marked to mid): $-52.37 on 108 fills, $2,661 traded.
- **Net:** $-15.16, pessimistic $-37.86. That is about $-18 per day (pessimistic $-45).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/04 | 5 | 7 | 2.39 | -3.42 | -1.03 | -2.22 | -4.62 | 698 |
| 20261221/04 | 6 | 2 | 0.97 | -2.32 | -1.35 | -1.86 | -1.00 | 741 |
| 20261221/05 | 7 | 15 | 3.97 | 12.70 | 16.67 | 14.48 | -1.40 | 698 |
| 20261221/06 | 9 | 24 | 4.56 | -33.32 | -28.77 | -31.17 | -4.85 | 919 |
| 20261221/07 | 4 | 11 | 2.43 | 7.03 | 9.46 | 8.28 | -3.46 | 881 |
| 20261221/08 | 5 | 12 | 3.06 | 1.22 | 4.28 | 2.79 | -2.69 | 964 |
| 20261221/09 | 5 | 4 | 3.67 | 1.54 | 5.21 | 3.35 | +0.66 | 940 |
| 20261221/10 | 4 | 0 | 0.25 | 1.61 | 1.86 | 1.73 | +nan | 942 |
| 20261221/10 | 6 | 14 | 2.00 | 2.20 | 4.20 | 3.08 | -2.09 | 993 |
| 20261221/11 | 3 | 0 | 0.49 | 2.74 | 3.23 | 2.95 | +nan | 996 |
| 20261221/12 | 4 | 2 | 0.95 | 1.90 | 2.85 | 2.29 | -1.25 | 855 |
| 20261221/13 | 4 | 0 | 0.82 | 0.00 | 0.82 | 0.37 | +nan | 855 |
| 20261221/14 | 5 | 3 | 1.00 | -0.88 | 0.12 | -0.45 | -5.00 | 843 |
| 20261221/15 | 3 | 1 | 1.35 | 1.02 | 2.36 | 1.55 | -12.00 | 804 |
| 20261221/15 | 3 | 0 | 0.44 | 0.00 | 0.44 | 0.18 | +nan | 804 |
| 20261221/16 | 5 | 0 | 1.07 | -2.62 | -1.55 | -2.20 | +nan | 801 |
| 20261221/17 | 6 | 0 | 0.77 | -2.25 | -1.48 | -1.93 | +nan | 799 |
| 20261221/18 | 8 | 0 | 0.88 | 30.27 | 31.15 | 30.58 | +nan | 829 |
| 20261221/19 | 6 | 7 | 1.19 | 2.20 | 3.39 | 2.67 | -0.21 | 838 |
| 20261221/20 | 5 | 4 | 1.29 | 2.49 | 3.78 | 3.00 | -2.91 | 850 |
| 20261221/23 | 8 | 2 | 0.68 | 8.28 | 8.96 | 8.56 | -2.35 | 821 |
| 20261222/00 | 7 | 4 | 1.38 | 0.80 | 2.18 | 1.34 | +1.59 | 819 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.00 | -50.98 | -33.98 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.97 | -21.21 | -16.24 |
| Teyonah Parris as Monica Rambeau? | 2.26 | -12.56 | -10.29 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 3.19 | -9.14 | -5.95 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -5.50 | -3.83 |
| Will India’s Unemployment Rate increase in December? | 1.89 | -3.35 | -1.46 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 6.95 | -7.96 | -1.02 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.15 | -0.08 | 6.07 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 15.54 | -4.32 | 11.22 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 6.20 | 16.57 | 22.77 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 13.50 | 15.80 | 29.30 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 11.17 | 27.17 | 38.35 |