# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 130 (111.7 h of data).
- **Reward:** $273.41 (pessimistic $122.16, optimistic $391.56).
- **Fill PnL** (marked to mid): $-275.69 on 511 fills, $9,223 traded.
- **Net:** $-2.28, pessimistic $-153.53. That is about $-0 per day (pessimistic $-33).
- **Hours with a positive net:** 73 of 130.

- **Open inventory now:** $855.92 across 27 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-54.95, pessimistic $-206.20. Inventory at liquidation $803.25 against $855.92 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.23% (pessimistic -15.35%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $44.01 (pessimistic $18.61, optimistic $60.51).
- **Fill PnL** (marked to mid): $-116.88 on 59 fills, $813 traded.
- **Net:** $-72.87, pessimistic $-98.26. That is about $-83 per day (pessimistic $-112).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261224/03 | 9 | 0 | 1.05 | -3.19 | -2.15 | -2.77 | +nan | 744 |
| 20261224/04 | 10 | 3 | 0.86 | 0.24 | 1.10 | 0.53 | +2.00 | 770 |
| 20261224/05 | 10 | 2 | 1.20 | -4.57 | -3.37 | -4.08 | +1.00 | 771 |
| 20261224/06 | 9 | 4 | 1.94 | 1.43 | 3.37 | 2.23 | -0.36 | 740 |
| 20261224/10 | 6 | 0 | 0.04 | 0.48 | 0.52 | 0.49 | +nan | 740 |
| 20261224/11 | 7 | 4 | 1.47 | -2.22 | -0.74 | -1.56 | -3.00 | 777 |
| 20261224/12 | 6 | 0 | 2.09 | 0.24 | 2.33 | 0.78 | +nan | 777 |
| 20261224/13 | 8 | 7 | 1.70 | -18.41 | -16.71 | -17.80 | -5.36 | 837 |
| 20261224/14 | 7 | 1 | 2.15 | 16.92 | 19.07 | 17.88 | -0.50 | 863 |
| 20261224/15 | 7 | 2 | 1.66 | -79.12 | -77.46 | -78.28 | -27.50 | 856 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 3.34 | -82.26 | -78.93 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.00 | -50.98 | -33.98 |
| Will Trump veto the chip export bill? | 7.30 | -26.52 | -19.22 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.97 | -21.21 | -16.24 |
| Will PPI YoY be 5.2% or less in December? | 9.61 | -22.00 | -12.39 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 6.12 | -17.29 | -11.18 |
| Teyonah Parris as Monica Rambeau? | 2.26 | -12.56 | -10.29 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 11.64 | -5.28 | 6.36 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| O/U 7.5 Rounds | 10.80 | 0.25 | 11.05 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 8.80 | 16.58 | 25.38 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 20.55 | 13.82 | 34.36 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 12.24 | 28.92 | 41.16 |