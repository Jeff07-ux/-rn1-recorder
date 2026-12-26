# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 164 (140.6 h of data).
- **Reward:** $571.11 (pessimistic $254.59, optimistic $792.30).
- **Fill PnL** (marked to mid): $-411.84 on 1,089 fills, $19,253 traded.
- **Net:** $159.27, pessimistic $-157.25. That is about $27 per day (pessimistic $-27).
- **Hours with a positive net:** 93 of 164.

- **Open inventory now:** $769.28 across 41 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $94.44, pessimistic $-222.08. Inventory at liquidation $704.45 against $769.28 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +15.93% (pessimistic -15.73%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $58.39 (pessimistic $23.39, optimistic $83.47).
- **Fill PnL** (marked to mid): $-59.06 on 130 fills, $2,431 traded.
- **Net:** $-0.67, pessimistic $-35.67. That is about $-1 per day (pessimistic $-41).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/01 | 12 | 2 | 2.79 | -3.74 | -0.95 | -2.42 | -1.87 | 641 |
| 20261224/01 | 14 | 3 | 2.33 | -0.45 | 1.89 | 0.50 | -1.74 | 777 |
| 20261224/02 | 13 | 4 | 4.60 | -5.43 | -0.84 | -3.33 | -0.98 | 835 |
| 20261224/03 | 13 | 0 | 4.07 | -1.42 | 2.65 | 0.36 | +nan | 834 |
| 20261224/04 | 14 | 13 | 2.88 | -13.09 | -10.21 | -11.94 | +0.24 | 827 |
| 20261224/05 | 15 | 7 | 4.95 | 0.36 | 5.31 | 2.56 | -0.18 | 727 |
| 20261224/06 | 12 | 7 | 3.16 | 13.52 | 16.68 | 14.80 | -0.76 | 772 |
| 20261224/10 | 10 | 0 | 0.07 | 5.04 | 5.10 | 5.06 | +nan | 777 |
| 20261224/11 | 14 | 4 | 2.77 | 18.81 | 21.58 | 20.00 | -8.69 | 735 |
| 20261224/12 | 13 | 4 | 4.10 | -2.20 | 1.91 | -0.57 | +0.61 | 778 |
| 20261224/13 | 15 | 8 | 5.29 | 4.23 | 9.52 | 6.46 | -0.62 | 636 |
| 20261224/14 | 13 | 3 | 5.26 | -1.17 | 4.08 | 1.14 | -0.97 | 632 |
| 20261224/15 | 13 | 6 | 4.86 | -28.48 | -23.63 | -26.23 | -8.59 | 678 |
| 20261224/16 | 13 | 3 | 2.00 | 7.22 | 9.22 | 8.03 | +0.07 | 714 |
| 20261224/16 | 13 | 2 | 2.19 | 2.11 | 4.30 | 2.93 | -0.50 | 734 |
| 20261224/17 | 18 | 11 | 4.14 | 5.94 | 10.09 | 7.70 | -1.50 | 657 |
| 20261224/18 | 16 | 6 | 3.77 | -4.11 | -0.34 | -2.58 | +0.10 | 680 |
| 20261224/19 | 12 | 6 | 3.72 | 2.23 | 5.95 | 3.83 | -1.12 | 629 |
| 20261224/20 | 11 | 4 | 2.99 | -0.44 | 2.55 | 0.74 | +0.50 | 629 |
| 20261224/21 | 14 | 9 | 4.41 | 6.67 | 11.08 | 8.43 | -2.67 | 683 |
| 20261224/21 | 13 | 1 | 0.65 | -8.38 | -7.73 | -8.11 | +1.00 | 670 |
| 20261224/22 | 14 | 4 | 1.69 | -0.26 | 1.43 | 0.46 | +0.45 | 674 |
| 20261224/23 | 15 | 9 | 1.95 | 36.97 | 38.92 | 37.79 | -4.58 | 719 |
| 20261225/00 | 10 | 10 | 3.33 | 40.97 | 44.30 | 42.25 | -0.31 | 756 |
| 20261225/01 | 11 | 1 | 3.59 | -4.75 | -1.15 | -3.23 | +0.50 | 752 |
| 20261225/02 | 14 | 7 | 3.03 | -1.27 | 1.75 | -0.09 | -0.02 | 774 |
| 20261225/03 | 13 | 0 | 1.18 | -0.20 | 0.98 | 0.28 | +nan | 773 |
| 20261225/03 | 13 | 0 | 1.50 | 1.35 | 2.85 | 1.98 | +nan | 775 |
| 20261225/04 | 11 | 8 | 1.87 | -2.61 | -0.74 | -1.90 | +0.14 | 744 |
| 20261225/05 | 11 | 10 | 3.08 | -7.08 | -4.00 | -5.93 | -2.47 | 754 |
| 20261225/06 | 13 | 6 | 3.66 | -4.97 | -1.31 | -3.55 | -1.57 | 768 |
| 20261225/07 | 12 | 10 | 6.79 | -3.14 | 3.65 | -0.19 | -1.49 | 764 |
| 20261225/08 | 9 | 9 | 1.08 | -0.44 | 0.65 | -0.03 | +0.59 | 771 |
| 20261225/08 | 8 | 0 | 1.01 | -0.96 | 0.05 | -0.59 | +nan | 770 |
| 20261225/09 | 11 | 8 | 3.10 | -11.92 | -8.82 | -10.70 | -0.93 | 831 |
| 20261225/10 | 15 | 11 | 4.34 | 10.53 | 14.87 | 12.34 | -1.90 | 765 |
| 20261225/11 | 13 | 4 | 2.00 | -2.33 | -0.33 | -1.56 | +0.29 | 761 |
| 20261225/12 | 10 | 6 | 2.13 | 2.15 | 4.29 | 2.96 | -5.80 | 753 |
| 20261225/13 | 10 | 3 | 2.89 | 0.78 | 3.67 | 2.02 | +0.45 | 743 |
| 20261225/17 | 9 | 1 | 0.88 | 3.28 | 4.16 | 3.58 | +0.50 | 754 |
| 20261225/18 | 12 | 11 | 2.81 | -6.78 | -3.97 | -5.63 | -3.96 | 744 |
| 20261225/19 | 13 | 1 | 3.01 | -10.68 | -7.67 | -9.51 | -2.00 | 743 |
| 20261225/20 | 13 | 5 | 1.70 | -5.58 | -3.88 | -4.99 | +0.32 | 722 |
| 20261225/21 | 14 | 5 | 2.59 | -3.05 | -0.46 | -1.99 | -0.76 | 710 |
| 20261225/22 | 12 | 9 | 2.41 | -2.93 | -0.52 | -1.99 | -0.97 | 725 |
| 20261225/22 | 11 | 0 | 0.19 | -0.04 | 0.14 | 0.03 | +nan | 725 |
| 20261225/23 | 12 | 5 | 1.61 | 0.27 | 1.88 | 0.92 | -0.28 | 727 |
| 20261226/00 | 13 | 10 | 1.94 | -8.69 | -6.75 | -7.89 | -3.35 | 769 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.23 | -36.88 | -28.65 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.37 | -34.10 | -26.73 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 9.79 | -30.93 | -21.14 |
| Will the Houthis successfully target shipping by December 31, 2026? | 2.92 | -24.00 | -21.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.78 | -21.16 | -19.38 |
| Will Trump veto the chip export bill? | 7.94 | -25.75 | -17.81 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 4.44 | -20.95 | -16.51 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will the median home value in the US be less than $403,000 on December 31? | 15.10 | 1.44 | 16.54 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 20.84 | -2.49 | 18.35 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 13.68 | 26.03 | 39.71 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 30.87 | 13.47 | 44.34 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 24.50 | 30.03 | 54.53 |
| O/U 7.5 Rounds | 25.64 | 34.73 | 60.37 |