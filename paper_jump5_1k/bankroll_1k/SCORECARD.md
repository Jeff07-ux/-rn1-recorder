# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 120 (102.7 h of data).
- **Reward:** $259.25 (pessimistic $116.54, optimistic $373.17).
- **Fill PnL** (marked to mid): $-187.49 on 488 fills, $8,940 traded.
- **Net:** $71.76, pessimistic $-70.95. That is about $17 per day (pessimistic $-17).
- **Hours with a positive net:** 68 of 120.

- **Open inventory now:** $746.98 across 26 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $51.93, pessimistic $-90.78. Inventory at liquidation $727.15 against $746.98 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +7.18% (pessimistic -7.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $49.19 (pessimistic $21.55, optimistic $72.00).
- **Fill PnL** (marked to mid): $-56.43 on 82 fills, $1,168 traded.
- **Net:** $-7.24, pessimistic $-34.88. That is about $-9 per day (pessimistic $-41).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261223/19 | 9 | 3 | 2.34 | -2.56 | -0.22 | -1.49 | -0.35 | 766 |
| 20261223/19 | 8 | 0 | 0.04 | 0.00 | 0.04 | 0.02 | +nan | 766 |
| 20261223/20 | 9 | 1 | 1.48 | -3.86 | -2.38 | -3.22 | +1.00 | 764 |
| 20261223/21 | 9 | 0 | 5.68 | -0.42 | 5.27 | 1.74 | +nan | 764 |
| 20261223/22 | 11 | 8 | 2.65 | -11.85 | -9.20 | -10.84 | -2.26 | 771 |
| 20261223/23 | 11 | 0 | 2.01 | 2.43 | 4.44 | 3.19 | +nan | 773 |
| 20261224/00 | 8 | 4 | 1.67 | 1.67 | 3.34 | 2.42 | -3.50 | 756 |
| 20261224/01 | 9 | 0 | 1.15 | -3.64 | -2.50 | -3.10 | +nan | 752 |
| 20261224/01 | 8 | 1 | 0.56 | -0.89 | -0.32 | -0.65 | -4.00 | 749 |
| 20261224/02 | 9 | 0 | 0.61 | -1.99 | -1.37 | -1.75 | +nan | 747 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.00 | -50.98 | -33.98 |
| Will Trump veto the chip export bill? | 7.30 | -26.52 | -19.22 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.97 | -21.21 | -16.24 |
| Will PPI YoY be 5.2% or less in December? | 9.61 | -22.00 | -12.39 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 4.36 | -15.68 | -11.32 |
| Teyonah Parris as Monica Rambeau? | 2.26 | -12.56 | -10.29 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -5.50 | -3.83 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 11.64 | -5.28 | 6.36 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| O/U 7.5 Rounds | 10.07 | 0.13 | 10.20 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 8.49 | 16.58 | 25.07 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 18.71 | 13.68 | 32.40 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 12.24 | 28.92 | 41.16 |