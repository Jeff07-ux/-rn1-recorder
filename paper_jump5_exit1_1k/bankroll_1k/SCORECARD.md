# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 308 (265.0 h of data).
- **Reward:** $729.14 (pessimistic $317.63, optimistic $1,000.79).
- **Fill PnL** (marked to mid): $-555.31 on 2,246 fills, $37,903 traded.
- **Net:** $173.83, pessimistic $-237.67. That is about $16 per day (pessimistic $-22).
- **Hours with a positive net:** 170 of 308.

- **Open inventory now:** $962.38 across 53 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $112.19, pessimistic $-299.31. Inventory at liquidation $900.74 against $962.38 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +17.38% (pessimistic -23.77%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $13.57 (pessimistic $5.38, optimistic $20.73).
- **Fill PnL** (marked to mid): $24.38 on 75 fills, $1,563 traded.
- **Net:** $37.95, pessimistic $29.76. That is about $43 per day (pessimistic $34).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/02 | 5 | 2 | 0.32 | -1.65 | -1.33 | -1.55 | +1.00 | 946 |
| 20261230/03 | 7 | 3 | 0.16 | -1.40 | -1.24 | -1.35 | -2.00 | 923 |
| 20261230/04 | 7 | 1 | 0.16 | 1.06 | 1.23 | 1.11 | +1.00 | 915 |
| 20261230/04 | 6 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 915 |
| 20261230/05 | 7 | 2 | 0.23 | -1.13 | -0.90 | -1.07 | +1.50 | 915 |
| 20261230/06 | 6 | 0 | 0.18 | -0.55 | -0.37 | -0.50 | +nan | 915 |
| 20261230/07 | 6 | 2 | 0.07 | 0.73 | 0.80 | 0.75 | +0.00 | 902 |
| 20261230/08 | 6 | 2 | 0.13 | 0.70 | 0.83 | 0.74 | +0.20 | 904 |
| 20261230/09 | 6 | 0 | 0.28 | -0.99 | -0.71 | -0.91 | +nan | 903 |
| 20261230/10 | 6 | 0 | 0.10 | -0.20 | -0.10 | -0.18 | +nan | 902 |
| 20261230/10 | 7 | 0 | 0.12 | -0.92 | -0.80 | -0.89 | +nan | 902 |
| 20261230/11 | 7 | 0 | 0.07 | 0.32 | 0.39 | 0.35 | +nan | 902 |
| 20261230/12 | 7 | 0 | 0.08 | -0.08 | 0.00 | -0.07 | +nan | 902 |
| 20261230/13 | 7 | 2 | 0.25 | -0.75 | -0.49 | -0.66 | +0.50 | 898 |
| 20261230/14 | 8 | 0 | 0.08 | -0.10 | -0.02 | -0.08 | +nan | 898 |
| 20261230/15 | 6 | 2 | 0.60 | -2.34 | -1.74 | -2.10 | -0.50 | 938 |
| 20261230/15 | 5 | 1 | 0.07 | -13.63 | -13.56 | -13.61 | -0.50 | 966 |
| 20261230/16 | 5 | 4 | 0.20 | 6.69 | 6.88 | 6.76 | -0.14 | 889 |
| 20261230/17 | 6 | 2 | 0.87 | 0.48 | 1.34 | 0.82 | -1.94 | 859 |
| 20261230/18 | 6 | 1 | 0.18 | -0.46 | -0.29 | -0.40 | -0.50 | 945 |
| 20261230/19 | 5 | 2 | 0.18 | 0.50 | 0.68 | 0.57 | +0.25 | 879 |
| 20261230/20 | 6 | 3 | 0.37 | -1.05 | -0.68 | -0.92 | -0.24 | 912 |
| 20261230/21 | 5 | 1 | 0.10 | -1.69 | -1.58 | -1.65 | -2.50 | 905 |
| 20261231/00 | 6 | 0 | 0.12 | -0.77 | -0.65 | -0.72 | +nan | 904 |
| 20261231/01 | 6 | 0 | 0.19 | 0.00 | 0.19 | 0.06 | +nan | 904 |
| 20261231/02 | 6 | 3 | 0.19 | 1.00 | 1.19 | 1.07 | +0.75 | 904 |
| 20261231/03 | 7 | 0 | 0.30 | 7.28 | 7.58 | 7.43 | +nan | 911 |
| 20261231/04 | 7 | 4 | 0.21 | 1.37 | 1.58 | 1.44 | +0.12 | 913 |
| 20261231/05 | 6 | 1 | 0.16 | 0.05 | 0.21 | 0.11 | -1.00 | 921 |
| 20261231/05 | 6 | 2 | 0.07 | 0.35 | 0.42 | 0.38 | +0.50 | 916 |
| 20261231/06 | 6 | 0 | 0.22 | -3.35 | -3.13 | -3.28 | +nan | 913 |
| 20261231/07 | 6 | 0 | 0.18 | -0.25 | -0.07 | -0.19 | +nan | 913 |
| 20261231/08 | 6 | 7 | 0.37 | 6.48 | 6.85 | 6.62 | +0.16 | 963 |
| 20261231/09 | 7 | 6 | 0.45 | 2.58 | 3.02 | 2.74 | -0.60 | 894 |
| 20261231/10 | 7 | 4 | 1.22 | -4.04 | -2.82 | -3.57 | -0.95 | 927 |
| 20261231/11 | 9 | 2 | 1.21 | -4.32 | -3.11 | -3.86 | +2.00 | 923 |
| 20261231/12 | 9 | 1 | 1.16 | 2.10 | 3.27 | 2.56 | +0.50 | 894 |
| 20261231/13 | 10 | 8 | 1.45 | 7.23 | 8.68 | 7.76 | -2.79 | 859 |
| 20261231/14 | 9 | 2 | 0.65 | -4.23 | -3.59 | -4.01 | -0.50 | 934 |
| 20261231/15 | 8 | 2 | 0.75 | -0.99 | -0.24 | -0.72 | +1.50 | 933 |
| 20261231/16 | 8 | 0 | 0.30 | 3.30 | 3.60 | 3.40 | +nan | 936 |
| 20261231/16 | 8 | 0 | 0.28 | -0.31 | -0.03 | -0.21 | +nan | 936 |
| 20261231/17 | 8 | 0 | 0.41 | -0.67 | -0.25 | -0.48 | +nan | 935 |
| 20261231/18 | 8 | 1 | 0.86 | 2.87 | 3.74 | 3.24 | -2.50 | 934 |
| 20261231/19 | 8 | 7 | 0.62 | -1.54 | -0.91 | -1.29 | -0.92 | 940 |
| 20261231/20 | 9 | 7 | 0.49 | 6.74 | 7.23 | 6.93 | -5.94 | 945 |
| 20261231/21 | 8 | 15 | 1.61 | 4.61 | 6.22 | 5.41 | +1.48 | 942 |
| 20261231/21 | 8 | 3 | 0.23 | -1.89 | -1.66 | -1.78 | -6.45 | 962 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.23 | -36.88 | -28.65 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 5.24 | -33.68 | -28.43 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 18.93 | -42.82 | -23.90 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 9.79 | -30.93 | -21.14 |
| Will the Houthis successfully target shipping by December 31, 2026? | 2.92 | -24.00 | -21.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.78 | -21.16 | -19.38 |
| Will Trump veto the chip export bill? | 7.94 | -25.75 | -17.81 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 15.52 | -3.08 | 12.44 |
| Will the median home value in the US be less than $403,000 on December 31? | 16.34 | 1.47 | 17.81 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 20.84 | -2.49 | 18.35 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 37.49 | -10.15 | 27.33 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 13.68 | 29.07 | 42.75 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 24.50 | 30.03 | 54.53 |
| O/U 7.5 Rounds | 25.64 | 34.73 | 60.37 |