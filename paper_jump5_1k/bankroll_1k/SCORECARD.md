# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 97 (83.5 h of data).
- **Reward:** $211.25 (pessimistic $95.44, optimistic $303.07).
- **Fill PnL** (marked to mid): $-133.19 on 410 fills, $7,790 traded.
- **Net:** $78.06, pessimistic $-37.75. That is about $22 per day (pessimistic $-11).
- **Hours with a positive net:** 55 of 97.

- **Open inventory now:** $742.36 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $55.03, pessimistic $-60.78. Inventory at liquidation $719.33 against $742.36 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.81% (pessimistic -3.78%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $34.48 (pessimistic $13.38, optimistic $53.10).
- **Fill PnL** (marked to mid): $-67.46 on 101 fills, $2,486 traded.
- **Net:** $-32.98, pessimistic $-54.08. That is about $-38 per day (pessimistic $-62).
- **Hours with a positive net:** 9 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261222/23 | 9 | 10 | 1.29 | -6.04 | -4.76 | -5.54 | -0.87 | 815 |
| 20261223/00 | 8 | 1 | 0.73 | 1.36 | 2.09 | 1.63 | +1.65 | 892 |
| 20261223/01 | 6 | 2 | 0.58 | 1.69 | 2.27 | 1.87 | +0.40 | 807 |
| 20261223/02 | 7 | 3 | 0.94 | -4.66 | -3.72 | -4.29 | -2.43 | 811 |
| 20261223/03 | 4 | 0 | 0.29 | -1.04 | -0.75 | -0.92 | +nan | 810 |
| 20261223/04 | 6 | 2 | 0.52 | 1.77 | 2.29 | 1.98 | +1.39 | 856 |
| 20261223/05 | 7 | 1 | 1.30 | -2.41 | -1.11 | -1.92 | -2.10 | 774 |
| 20261223/06 | 9 | 5 | 2.46 | -6.96 | -4.50 | -6.06 | -1.34 | 770 |
| 20261223/07 | 6 | 4 | 1.19 | -2.13 | -0.95 | -1.69 | -0.74 | 742 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.00 | -50.98 | -33.98 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.97 | -21.21 | -16.24 |
| Teyonah Parris as Monica Rambeau? | 2.26 | -12.56 | -10.29 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 7.42 | -14.08 | -6.65 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 3.19 | -9.14 | -5.95 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -5.50 | -3.83 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 1.50 | -4.19 | -2.69 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 11.44 | -6.00 | 5.43 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.15 | -0.08 | 6.07 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 7.82 | 16.58 | 24.39 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 14.35 | 16.86 | 31.21 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 12.09 | 30.51 | 42.60 |