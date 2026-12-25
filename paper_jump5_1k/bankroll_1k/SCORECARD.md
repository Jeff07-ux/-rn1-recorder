# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 161 (138.5 h of data).
- **Reward:** $308.18 (pessimistic $136.44, optimistic $444.81).
- **Fill PnL** (marked to mid): $-261.44 on 566 fills, $10,239 traded.
- **Net:** $46.74, pessimistic $-125.00. That is about $8 per day (pessimistic $-22).
- **Hours with a positive net:** 91 of 161.

- **Open inventory now:** $805.03 across 32 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $16.88, pessimistic $-154.86. Inventory at liquidation $775.17 against $805.03 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +4.67% (pessimistic -12.50%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $23.99 (pessimistic $9.70, optimistic $36.57).
- **Fill PnL** (marked to mid): $-26.58 on 34 fills, $699 traded.
- **Net:** $-2.59, pessimistic $-16.88. That is about $-3 per day (pessimistic $-19).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261224/16 | 6 | 2 | 0.33 | 18.74 | 19.08 | 18.88 | +1.00 | 890 |
| 20261224/16 | 7 | 0 | 0.60 | 0.29 | 0.90 | 0.52 | +nan | 890 |
| 20261224/17 | 10 | 6 | 2.05 | 18.85 | 20.90 | 19.72 | -0.58 | 849 |
| 20261224/18 | 8 | 1 | 2.05 | -7.22 | -5.17 | -6.37 | +0.00 | 840 |
| 20261224/19 | 6 | 2 | 1.78 | -5.93 | -4.14 | -5.15 | -2.50 | 794 |
| 20261224/20 | 6 | 6 | 2.24 | 9.03 | 11.27 | 10.03 | +1.01 | 713 |
| 20261224/21 | 6 | 4 | 1.73 | 7.07 | 8.80 | 7.79 | -0.17 | 760 |
| 20261224/21 | 7 | 0 | 0.41 | -2.44 | -2.04 | -2.24 | +nan | 758 |
| 20261224/22 | 8 | 0 | 1.34 | -6.37 | -5.03 | -5.81 | +nan | 751 |
| 20261224/23 | 9 | 3 | 0.90 | 2.74 | 3.64 | 3.06 | +1.00 | 735 |
| 20261225/00 | 7 | 1 | 0.77 | 8.02 | 8.78 | 8.37 | -2.50 | 776 |
| 20261225/01 | 5 | 1 | 1.79 | -3.65 | -1.86 | -2.83 | -2.50 | 769 |
| 20261225/02 | 8 | 0 | 0.79 | -1.05 | -0.26 | -0.75 | +nan | 768 |
| 20261225/03 | 7 | 0 | 0.45 | -1.54 | -1.10 | -1.38 | +nan | 766 |
| 20261225/03 | 7 | 0 | 0.61 | 0.50 | 1.11 | 0.73 | +nan | 767 |
| 20261225/04 | 7 | 0 | 0.71 | -6.01 | -5.30 | -5.73 | +nan | 761 |
| 20261225/05 | 6 | 0 | 1.19 | 1.05 | 2.24 | 1.58 | +nan | 762 |
| 20261225/06 | 8 | 6 | 1.43 | -9.53 | -8.10 | -8.97 | -1.85 | 794 |
| 20261225/07 | 8 | 1 | 2.22 | 1.70 | 3.92 | 2.76 | -3.00 | 784 |
| 20261225/08 | 5 | 1 | 1.10 | 6.11 | 7.21 | 6.55 | +1.00 | 766 |
| 20261225/08 | 5 | 2 | 0.72 | 1.02 | 1.74 | 1.28 | +1.00 | 743 |
| 20261225/09 | 6 | 7 | 1.33 | -6.89 | -5.56 | -6.36 | -2.64 | 799 |
| 20261225/10 | 10 | 3 | 1.58 | 1.86 | 3.44 | 2.44 | -1.50 | 816 |
| 20261225/11 | 9 | 0 | 0.91 | -2.47 | -1.56 | -2.12 | +nan | 814 |
| 20261225/12 | 7 | 5 | 1.77 | 4.09 | 5.86 | 4.74 | -2.33 | 804 |
| 20261225/13 | 7 | 0 | 0.62 | 1.15 | 1.77 | 1.41 | +nan | 805 |
| 20261225/17 | 6 | 0 | 0.49 | 0.32 | 0.81 | 0.50 | +nan | 805 |
| 20261225/18 | 6 | 0 | 1.18 | -0.50 | 0.68 | -0.03 | +nan | 805 |
| 20261225/19 | 8 | 1 | 0.58 | -0.60 | -0.02 | -0.38 | -0.50 | 848 |
| 20261225/20 | 9 | 1 | 0.73 | 1.32 | 2.05 | 1.57 | +2.00 | 822 |
| 20261225/21 | 8 | 2 | 0.38 | -15.41 | -15.02 | -15.27 | +0.00 | 805 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 6.49 | -59.98 | -53.49 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.00 | -50.98 | -33.98 |
| Will Trump veto the chip export bill? | 7.30 | -26.52 | -19.23 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.97 | -21.21 | -16.24 |
| Will PPI YoY be 5.2% or less in December? | 9.61 | -22.00 | -12.39 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 6.12 | -17.29 | -11.18 |
| McEntee's Republican nomination odds hit 12% by March 31? | 2.52 | -13.00 | -10.48 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 11.14 | -4.04 | 7.10 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.06 | 16.58 | 25.64 |
| O/U 7.5 Rounds | 12.56 | 17.10 | 29.65 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 25.37 | 10.26 | 35.63 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 12.24 | 28.92 | 41.16 |