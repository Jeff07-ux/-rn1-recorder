# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 345 (296.8 h of data).
- **Reward:** $740.24 (pessimistic $322.72, optimistic $1,017.60).
- **Fill PnL** (marked to mid): $-593.73 on 2,292 fills, $38,695 traded.
- **Net:** $146.51, pessimistic $-271.01. That is about $12 per day (pessimistic $-22).
- **Hours with a positive net:** 190 of 345.

- **Open inventory now:** $866.70 across 53 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $88.18, pessimistic $-329.34. Inventory at liquidation $808.37 against $866.70 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +14.65% (pessimistic -27.10%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $7.82 (pessimistic $3.70, optimistic $11.38).
- **Fill PnL** (marked to mid): $-27.31 on 21 fills, $555 traded.
- **Net:** $-19.49, pessimistic $-23.61. That is about $-22 per day (pessimistic $-27).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/22 | 8 | 5 | 1.12 | 1.60 | 2.72 | 2.08 | +0.38 | 953 |
| 20261231/23 | 7 | 3 | 0.50 | 2.36 | 2.86 | 2.56 | +1.05 | 946 |
| 20270101/00 | 7 | 13 | 0.29 | -26.03 | -25.75 | -25.92 | -2.83 | 919 |
| 20270101/01 | 8 | 0 | 0.39 | 4.52 | 4.90 | 4.69 | +nan | 923 |
| 20270101/02 | 7 | 0 | 0.46 | 5.15 | 5.61 | 5.34 | +nan | 929 |
| 20270101/03 | 7 | 0 | 0.29 | 2.25 | 2.54 | 2.39 | +nan | 931 |
| 20270101/09 | 5 | 0 | 0.00 | 0.35 | 0.36 | 0.36 | +nan | 931 |
| 20270101/10 | 5 | 0 | 0.04 | -0.32 | -0.27 | -0.30 | +nan | 931 |
| 20270101/11 | 5 | 4 | 0.03 | -0.59 | -0.56 | -0.58 | +0.03 | 930 |
| 20270101/12 | 6 | 0 | 0.03 | 0.08 | 0.10 | 0.08 | +nan | 930 |
| 20270101/13 | 6 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 930 |
| 20270101/14 | 6 | 0 | 0.10 | -0.90 | -0.81 | -0.87 | +nan | 929 |
| 20270101/15 | 5 | 0 | 0.01 | 0.43 | 0.44 | 0.43 | +nan | 930 |
| 20270101/15 | 5 | 1 | 0.01 | -0.38 | -0.37 | -0.38 | -0.50 | 998 |
| 20270101/16 | 5 | 0 | 0.03 | 0.25 | 0.28 | 0.26 | +nan | 999 |
| 20270101/17 | 6 | 0 | 0.03 | -0.20 | -0.17 | -0.19 | +nan | 998 |
| 20270101/18 | 6 | 0 | 0.08 | -0.81 | -0.73 | -0.78 | +nan | 998 |
| 20270101/19 | 4 | 0 | 0.01 | 0.00 | 0.01 | 0.00 | +nan | 998 |
| 20270101/20 | 6 | 0 | 0.18 | -0.72 | -0.55 | -0.65 | +nan | 997 |
| 20270101/20 | 6 | 0 | 0.12 | -1.81 | -1.69 | -1.75 | +nan | 995 |
| 20270101/21 | 6 | 2 | 0.31 | -2.96 | -2.65 | -2.86 | -2.96 | 927 |
| 20270101/22 | 6 | 1 | 0.60 | 0.11 | 0.71 | 0.34 | +0.50 | 959 |
| 20270101/23 | 5 | 2 | 0.45 | 1.57 | 2.02 | 1.73 | +0.50 | 959 |
| 20270102/00 | 5 | 4 | 0.20 | 5.42 | 5.62 | 5.48 | +0.26 | 956 |
| 20270102/01 | 6 | 2 | 0.51 | -0.12 | 0.38 | 0.10 | -0.50 | 957 |
| 20270102/02 | 6 | 0 | 0.08 | -0.54 | -0.46 | -0.51 | +nan | 957 |
| 20270102/02 | 5 | 1 | 0.09 | 0.31 | 0.40 | 0.35 | -0.00 | 916 |
| 20270102/03 | 7 | 0 | 0.23 | 0.90 | 1.14 | 1.01 | +nan | 917 |
| 20270102/04 | 6 | 0 | 0.19 | -0.90 | -0.71 | -0.83 | +nan | 916 |
| 20270102/05 | 7 | 1 | 0.50 | 1.65 | 2.15 | 1.88 | -0.50 | 927 |
| 20270102/06 | 6 | 4 | 0.53 | -6.69 | -6.16 | -6.50 | -0.18 | 901 |
| 20270102/07 | 5 | 0 | 0.49 | -0.02 | 0.47 | 0.16 | +nan | 901 |
| 20270102/07 | 5 | 0 | 0.03 | -1.00 | -0.97 | -0.99 | +nan | 900 |
| 20270102/08 | 6 | 1 | 0.09 | -0.63 | -0.53 | -0.59 | -7.50 | 893 |
| 20270102/09 | 7 | 0 | 1.92 | -6.86 | -4.94 | -5.50 | +nan | 886 |
| 20270102/10 | 6 | 0 | 0.65 | 0.72 | 1.37 | 1.05 | +nan | 887 |
| 20270102/11 | 7 | 2 | 0.51 | -14.62 | -14.11 | -14.45 | +0.50 | 867 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.23 | -36.88 | -28.65 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 5.24 | -33.68 | -28.43 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 18.93 | -42.82 | -23.90 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 9.79 | -30.93 | -21.14 |
| Will the Houthis successfully target shipping by December 31, 2026? | 2.92 | -24.00 | -21.08 |
| Next Grok Model (4.8+) released by January 7, 2027? | 5.57 | -25.90 | -20.33 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.78 | -21.16 | -19.38 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 20.11 | -4.17 | 15.94 |
| Will the median home value in the US be less than $403,000 on December 31? | 16.34 | 1.47 | 17.81 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 20.84 | -2.49 | 18.35 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 37.49 | -10.15 | 27.33 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 13.68 | 29.07 | 42.75 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 24.50 | 30.03 | 54.53 |
| O/U 7.5 Rounds | 25.64 | 34.73 | 60.37 |