# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 139 (118.8 h of data).
- **Reward:** $509.39 (pessimistic $229.91, optimistic $704.47).
- **Fill PnL** (marked to mid): $-393.75 on 949 fills, $16,730 traded.
- **Net:** $115.63, pessimistic $-163.84. That is about $23 per day (pessimistic $-33).
- **Hours with a positive net:** 80 of 139.

- **Open inventory now:** $718.93 across 39 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $84.77, pessimistic $-194.70. Inventory at liquidation $688.07 against $718.93 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +11.56% (pessimistic -16.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $77.87 (pessimistic $33.02, optimistic $108.50).
- **Fill PnL** (marked to mid): $29.97 on 123 fills, $2,637 traded.
- **Net:** $107.84, pessimistic $62.99. That is about $128 per day (pessimistic $75).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.23 | -36.88 | -28.65 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.73 | -32.00 | -26.27 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 9.79 | -30.93 | -21.14 |
| Will the Houthis successfully target shipping by December 31, 2026? | 2.92 | -24.00 | -21.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.78 | -21.16 | -19.38 |
| Will Trump veto the chip export bill? | 7.94 | -25.75 | -17.81 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 4.44 | -20.95 | -16.51 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 24.14 | -12.84 | 11.30 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will the median home value in the US be less than $403,000 on December 31? | 15.10 | 1.44 | 16.54 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 20.84 | -2.49 | 18.35 |
| O/U 7.5 Rounds | 25.64 | -7.07 | 18.57 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 18.41 | 14.87 | 33.27 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 13.68 | 26.03 | 39.71 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 24.50 | 30.03 | 54.53 |