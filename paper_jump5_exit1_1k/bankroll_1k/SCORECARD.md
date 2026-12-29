# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 242 (207.9 h of data).
- **Reward:** $705.25 (pessimistic $308.70, optimistic $965.51).
- **Fill PnL** (marked to mid): $-546.11 on 2,089 fills, $34,447 traded.
- **Net:** $159.15, pessimistic $-237.41. That is about $18 per day (pessimistic $-27).
- **Hours with a positive net:** 139 of 242.

- **Open inventory now:** $960.68 across 51 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $93.23, pessimistic $-303.33. Inventory at liquidation $894.76 against $960.68 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +15.91% (pessimistic -23.74%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $22.25 (pessimistic $8.85, optimistic $34.96).
- **Fill PnL** (marked to mid): $-26.71 on 121 fills, $2,371 traded.
- **Net:** $-4.46, pessimistic $-17.87. That is about $-5 per day (pessimistic $-21).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/05 | 13 | 10 | 0.53 | -1.70 | -1.17 | -1.52 | +0.38 | 755 |
| 20261227/06 | 16 | 4 | 0.76 | 0.43 | 1.19 | 0.70 | -2.40 | 704 |
| 20261227/07 | 16 | 5 | 0.83 | 1.28 | 2.11 | 1.59 | +0.10 | 745 |
| 20261227/08 | 15 | 12 | 2.48 | -2.36 | 0.11 | -1.42 | -0.66 | 709 |
| 20261227/09 | 14 | 16 | 3.20 | 0.25 | 3.45 | 1.75 | -0.30 | 736 |
| 20261227/09 | 12 | 0 | 0.09 | -0.02 | 0.06 | 0.01 | +nan | 736 |
| 20261227/10 | 15 | 21 | 2.81 | -16.69 | -13.88 | -15.28 | -2.83 | 753 |
| 20261227/11 | 17 | 58 | 4.19 | 8.88 | 13.08 | 10.54 | +0.21 | 781 |
| 20261227/12 | 15 | 74 | 7.01 | 15.15 | 22.16 | 18.54 | -0.01 | 781 |
| 20261227/13 | 16 | 53 | 3.58 | -1.13 | 2.45 | 0.35 | +0.10 | 738 |
| 20261227/14 | 17 | 76 | 8.72 | -23.44 | -14.72 | -19.73 | +0.17 | 822 |
| 20261227/15 | 15 | 53 | 1.43 | -7.84 | -6.40 | -7.26 | +0.12 | 827 |
| 20261227/15 | 17 | 21 | 0.33 | -8.13 | -7.80 | -8.01 | -0.45 | 792 |
| 20261227/16 | 17 | 20 | 2.55 | 1.92 | 4.47 | 2.94 | +0.74 | 763 |
| 20261227/17 | 17 | 63 | 5.39 | -2.84 | 2.54 | -0.29 | +0.01 | 795 |
| 20261227/18 | 16 | 49 | 2.45 | -30.02 | -27.57 | -29.05 | -0.92 | 757 |
| 20261227/19 | 17 | 65 | 2.74 | -22.18 | -19.44 | -21.02 | -0.63 | 811 |
| 20261227/20 | 15 | 5 | 1.77 | 0.28 | 2.05 | 1.01 | +2.11 | 808 |
| 20261227/20 | 13 | 4 | 0.36 | 0.01 | 0.37 | 0.15 | -0.10 | 833 |
| 20261227/21 | 14 | 5 | 2.39 | 3.82 | 6.20 | 4.40 | +0.17 | 840 |
| 20261227/22 | 15 | 14 | 0.93 | -3.55 | -2.62 | -3.21 | -1.82 | 910 |
| 20261227/23 | 13 | 16 | 0.98 | -3.27 | -2.28 | -2.90 | -1.98 | 876 |
| 20261228/00 | 13 | 15 | 1.44 | -3.44 | -2.00 | -2.91 | -0.45 | 851 |
| 20261228/01 | 15 | 12 | 1.01 | 0.87 | 1.88 | 1.22 | +0.53 | 883 |
| 20261228/02 | 14 | 1 | 0.21 | -0.43 | -0.21 | -0.34 | +0.50 | 878 |
| 20261228/08 | 12 | 32 | 1.58 | -0.21 | 1.36 | 0.32 | -0.06 | 873 |
| 20261228/09 | 12 | 12 | 1.58 | -1.45 | 0.13 | -0.83 | +0.14 | 875 |
| 20261228/10 | 11 | 13 | 3.66 | 2.40 | 6.06 | 3.98 | +0.62 | 957 |
| 20261228/11 | 10 | 19 | 7.49 | -0.96 | 6.53 | 2.00 | -0.38 | 919 |
| 20261228/12 | 11 | 6 | 1.26 | -3.31 | -2.05 | -2.84 | -0.38 | 882 |
| 20261228/13 | 9 | 3 | 0.36 | -5.95 | -5.59 | -5.80 | -2.87 | 922 |
| 20261228/13 | 10 | 0 | 0.14 | 1.39 | 1.53 | 1.45 | +nan | 923 |
| 20261228/14 | 11 | 0 | 0.12 | -4.83 | -4.70 | -4.78 | +nan | 918 |
| 20261228/15 | 11 | 6 | 0.42 | -3.53 | -3.11 | -3.36 | +0.05 | 923 |
| 20261228/16 | 11 | 4 | 1.19 | -4.54 | -3.35 | -4.02 | -2.04 | 960 |
| 20261228/17 | 11 | 6 | 0.46 | 1.11 | 1.57 | 1.27 | -1.68 | 914 |
| 20261228/18 | 10 | 3 | 0.11 | -1.30 | -1.19 | -1.27 | +0.35 | 922 |
| 20261228/19 | 10 | 0 | 0.04 | -1.20 | -1.16 | -1.19 | +nan | 921 |
| 20261228/19 | 10 | 2 | 0.17 | 0.42 | 0.58 | 0.47 | -1.44 | 908 |
| 20261228/20 | 9 | 1 | 0.23 | -0.22 | 0.02 | -0.14 | +0.00 | 900 |
| 20261228/21 | 9 | 1 | 0.14 | 1.02 | 1.15 | 1.06 | +0.50 | 879 |
| 20261228/22 | 10 | 4 | 1.31 | -0.93 | 0.37 | -0.34 | -0.28 | 878 |
| 20261228/23 | 11 | 1 | 1.03 | -0.09 | 0.94 | 0.31 | +0.50 | 896 |
| 20261229/00 | 8 | 1 | 0.19 | -3.13 | -2.94 | -3.07 | -1.00 | 964 |
| 20261229/00 | 7 | 0 | 0.10 | 3.14 | 3.25 | 3.18 | +nan | 967 |
| 20261229/01 | 7 | 5 | 0.16 | -0.71 | -0.55 | -0.66 | +0.52 | 965 |
| 20261229/02 | 7 | 0 | 0.13 | -1.41 | -1.28 | -1.36 | +nan | 964 |
| 20261229/03 | 7 | 1 | 0.16 | -1.98 | -1.82 | -1.91 | +0.50 | 961 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.23 | -36.88 | -28.65 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 5.24 | -33.68 | -28.43 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 18.93 | -42.82 | -23.90 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 9.79 | -30.93 | -21.14 |
| Will the Houthis successfully target shipping by December 31, 2026? | 2.92 | -24.00 | -21.08 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 17.11 | -37.85 | -20.74 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.78 | -21.16 | -19.38 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 15.52 | -3.08 | 12.44 |
| Will the median home value in the US be less than $403,000 on December 31? | 16.34 | 1.47 | 17.81 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 20.84 | -2.49 | 18.35 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 37.49 | -5.75 | 31.73 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 13.68 | 29.07 | 42.75 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 24.50 | 30.03 | 54.53 |
| O/U 7.5 Rounds | 25.64 | 34.73 | 60.37 |