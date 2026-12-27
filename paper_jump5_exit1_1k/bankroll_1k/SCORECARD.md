# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 207 (177.6 h of data).
- **Reward:** $661.01 (pessimistic $291.11, optimistic $905.24).
- **Fill PnL** (marked to mid): $-460.98 on 1,700 fills, $27,928 traded.
- **Net:** $200.02, pessimistic $-169.87. That is about $27 per day (pessimistic $-23).
- **Hours with a positive net:** 121 of 207.

- **Open inventory now:** $791.93 across 49 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $139.76, pessimistic $-230.13. Inventory at liquidation $731.67 against $791.93 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +20.00% (pessimistic -16.99%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 17 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $55.46 (pessimistic $22.10, optimistic $62.88).
- **Fill PnL** (marked to mid): $-35.83 on 454 fills, $6,382 traded.
- **Net:** $19.63, pessimistic $-13.73. That is about $23 per day (pessimistic $-16).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/21 | 14 | 5 | 2.59 | -3.05 | -0.46 | -1.99 | -0.76 | 710 |
| 20261225/22 | 12 | 9 | 2.41 | -2.93 | -0.52 | -1.99 | -0.97 | 725 |
| 20261225/22 | 11 | 0 | 0.19 | -0.04 | 0.14 | 0.03 | +nan | 725 |
| 20261225/23 | 12 | 5 | 1.61 | 0.27 | 1.88 | 0.92 | -0.28 | 727 |
| 20261226/00 | 13 | 10 | 1.94 | -8.69 | -6.75 | -7.89 | -3.35 | 769 |
| 20261226/01 | 16 | 11 | 2.11 | 1.79 | 3.90 | 2.64 | -0.26 | 753 |
| 20261226/02 | 14 | 14 | 2.90 | -1.88 | 1.02 | -0.66 | -0.62 | 768 |
| 20261226/03 | 14 | 6 | 2.37 | 0.14 | 2.51 | 1.07 | -0.87 | 783 |
| 20261226/04 | 13 | 2 | 0.75 | -1.95 | -1.20 | -1.64 | -1.60 | 821 |
| 20261226/04 | 12 | 2 | 1.36 | -2.06 | -0.71 | -1.50 | +0.00 | 816 |
| 20261226/05 | 15 | 6 | 2.62 | 0.84 | 3.46 | 1.96 | +0.35 | 804 |
| 20261226/06 | 16 | 8 | 3.55 | -0.60 | 2.95 | 0.88 | -0.35 | 825 |
| 20261226/07 | 10 | 11 | 1.97 | 1.83 | 3.80 | 2.60 | +0.76 | 852 |
| 20261226/08 | 11 | 6 | 2.09 | -4.40 | -2.31 | -3.49 | +0.33 | 849 |
| 20261226/09 | 11 | 9 | 0.36 | 1.42 | 1.78 | 1.56 | -2.89 | 792 |
| 20261226/09 | 10 | 2 | 0.55 | 0.33 | 0.88 | 0.55 | +0.50 | 780 |
| 20261226/10 | 13 | 12 | 1.54 | -3.56 | -2.02 | -2.87 | -2.10 | 796 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.23 | -36.88 | -28.65 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 5.24 | -33.68 | -28.43 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 13.24 | -36.50 | -23.26 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 9.79 | -30.93 | -21.14 |
| Will the Houthis successfully target shipping by December 31, 2026? | 2.92 | -24.00 | -21.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.78 | -21.16 | -19.38 |
| Will Trump veto the chip export bill? | 7.94 | -25.75 | -17.81 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will the median home value in the US be less than $403,000 on December 31? | 15.10 | 1.46 | 16.56 |
| Will 4 Jensen Huang affairs be reported by December 31? | 21.16 | -3.58 | 17.58 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 20.84 | -2.49 | 18.35 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 13.68 | 29.03 | 42.72 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 36.77 | 14.45 | 51.22 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 24.50 | 30.03 | 54.53 |
| O/U 7.5 Rounds | 25.64 | 34.73 | 60.37 |