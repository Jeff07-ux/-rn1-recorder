# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 224 (192.7 h of data).
- **Reward:** $698.79 (pessimistic $306.11, optimistic $955.53).
- **Fill PnL** (marked to mid): $-523.36 on 2,051 fills, $33,704 traded.
- **Net:** $175.43, pessimistic $-217.25. That is about $22 per day (pessimistic $-27).
- **Hours with a positive net:** 131 of 224.

- **Open inventory now:** $881.93 across 50 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $113.64, pessimistic $-279.04. Inventory at liquidation $820.14 against $881.93 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +17.54% (pessimistic -21.72%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $65.86 (pessimistic $27.33, optimistic $82.04).
- **Fill PnL** (marked to mid): $-95.57 on 707 fills, $10,763 traded.
- **Net:** $-29.71, pessimistic $-68.24. That is about $-34 per day (pessimistic $-77).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/11 | 12 | 0 | 0.88 | -2.73 | -1.86 | -2.43 | +nan | 793 |
| 20261226/12 | 13 | 7 | 1.54 | -0.84 | 0.70 | -0.25 | -0.01 | 787 |
| 20261226/13 | 13 | 17 | 2.10 | -3.58 | -1.48 | -2.72 | +0.29 | 783 |
| 20261226/14 | 15 | 20 | 2.55 | 8.90 | 11.45 | 9.92 | +0.48 | 720 |
| 20261226/15 | 12 | 0 | 0.33 | -0.21 | 0.12 | -0.10 | +nan | 720 |
| 20261226/15 | 13 | 11 | 2.80 | -4.17 | -1.37 | -2.91 | -1.16 | 772 |
| 20261226/16 | 12 | 13 | 2.06 | -2.57 | -0.50 | -1.52 | -0.73 | 724 |
| 20261226/17 | 13 | 7 | 2.01 | -0.10 | 1.91 | 0.86 | -1.23 | 772 |
| 20261226/18 | 13 | 3 | 1.42 | 1.43 | 2.85 | 1.98 | +0.19 | 734 |
| 20261226/19 | 12 | 27 | 2.49 | 1.18 | 3.67 | 2.20 | +0.11 | 780 |
| 20261226/20 | 11 | 3 | 0.80 | 1.17 | 1.97 | 1.48 | +0.04 | 728 |
| 20261226/23 | 16 | 1 | 1.45 | -0.50 | 0.95 | 0.05 | +1.00 | 721 |
| 20261227/00 | 15 | 0 | 3.14 | -0.99 | 2.15 | -0.28 | +nan | 720 |
| 20261227/01 | 13 | 0 | 3.59 | -0.10 | 3.48 | 0.52 | +nan | 720 |
| 20261227/02 | 13 | 1 | 0.79 | -0.89 | -0.10 | -0.55 | +1.50 | 702 |
| 20261227/03 | 16 | 4 | 2.49 | -1.19 | 1.30 | -0.23 | -2.35 | 751 |
| 20261227/04 | 15 | 5 | 0.87 | -1.09 | -0.22 | -0.74 | -0.15 | 729 |
| 20261227/04 | 13 | 0 | 0.45 | 0.59 | 1.04 | 0.75 | +nan | 730 |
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
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 13.68 | 29.07 | 42.75 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 37.12 | 14.45 | 51.57 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 24.50 | 30.03 | 54.53 |
| O/U 7.5 Rounds | 25.64 | 34.73 | 60.37 |