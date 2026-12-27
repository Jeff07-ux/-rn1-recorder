# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 195 (167.4 h of data).
- **Reward:** $340.59 (pessimistic $149.19, optimistic $488.71).
- **Fill PnL** (marked to mid): $-258.31 on 709 fills, $12,665 traded.
- **Net:** $82.28, pessimistic $-109.12. That is about $12 per day (pessimistic $-16).
- **Hours with a positive net:** 109 of 195.

- **Open inventory now:** $805.23 across 36 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $56.92, pessimistic $-134.48. Inventory at liquidation $779.87 against $805.23 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +8.23% (pessimistic -10.91%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $20.46 (pessimistic $7.37, optimistic $27.84).
- **Fill PnL** (marked to mid): $5.35 on 105 fills, $1,874 traded.
- **Net:** $25.82, pessimistic $12.72. That is about $30 per day (pessimistic $15).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261225/22 | 9 | 3 | 1.70 | -2.99 | -1.29 | -2.17 | +0.25 | 770 |
| 20261225/22 | 9 | 0 | 0.09 | -0.05 | 0.04 | -0.02 | +nan | 770 |
| 20261225/23 | 10 | 7 | 0.96 | -0.64 | 0.32 | -0.26 | +0.08 | 783 |
| 20261226/00 | 11 | 11 | 2.22 | 8.54 | 10.76 | 10.04 | -1.21 | 774 |
| 20261226/01 | 12 | 1 | 2.09 | -3.43 | -1.33 | -2.70 | -0.45 | 770 |
| 20261226/02 | 10 | 8 | 1.75 | 1.57 | 3.32 | 2.28 | -0.91 | 827 |
| 20261226/03 | 10 | 0 | 0.87 | -2.88 | -2.02 | -2.57 | +nan | 825 |
| 20261226/04 | 10 | 1 | 0.59 | 1.91 | 2.50 | 2.13 | -2.50 | 809 |
| 20261226/04 | 9 | 0 | 0.60 | -0.79 | -0.19 | -0.55 | +nan | 809 |
| 20261226/05 | 11 | 7 | 1.06 | -3.45 | -2.39 | -3.03 | -1.17 | 783 |
| 20261226/06 | 11 | 5 | 0.64 | -3.12 | -2.48 | -2.89 | -1.00 | 780 |
| 20261226/07 | 8 | 16 | 2.27 | -0.69 | 1.58 | 0.15 | +0.16 | 787 |
| 20261226/08 | 9 | 3 | 1.09 | -5.18 | -4.09 | -4.77 | -3.50 | 829 |
| 20261226/09 | 9 | 3 | 0.58 | -1.39 | -0.82 | -1.20 | -0.37 | 756 |
| 20261226/09 | 9 | 0 | 0.21 | -0.55 | -0.33 | -0.47 | +nan | 755 |
| 20261226/10 | 11 | 3 | 1.21 | -2.76 | -1.55 | -2.20 | -4.70 | 753 |
| 20261226/11 | 10 | 2 | 0.95 | -2.85 | -1.90 | -2.54 | +1.11 | 782 |
| 20261226/12 | 10 | 0 | 0.82 | 1.25 | 2.07 | 1.60 | +nan | 783 |
| 20261226/13 | 10 | 4 | 1.33 | 5.85 | 7.18 | 6.36 | +1.14 | 766 |
| 20261226/14 | 9 | 9 | 1.45 | 1.35 | 2.79 | 1.89 | +0.29 | 796 |
| 20261226/15 | 8 | 0 | 0.08 | -0.36 | -0.28 | -0.33 | +nan | 796 |
| 20261226/15 | 9 | 9 | 1.36 | 0.68 | 2.05 | 1.32 | -1.38 | 854 |
| 20261226/16 | 9 | 10 | 0.85 | 15.14 | 16.00 | 15.48 | -2.24 | 832 |
| 20261226/17 | 10 | 7 | 1.36 | 5.24 | 6.60 | 5.82 | -0.05 | 889 |
| 20261226/18 | 9 | 8 | 0.33 | -0.09 | 0.24 | 0.05 | -0.17 | 841 |
| 20261226/19 | 7 | 18 | 1.10 | 5.66 | 6.77 | 6.12 | +0.21 | 810 |
| 20261226/20 | 8 | 0 | 0.09 | -0.01 | 0.08 | 0.03 | +nan | 810 |
| 20261226/23 | 11 | 3 | 0.50 | -1.24 | -0.74 | -1.07 | +0.50 | 820 |
| 20261227/00 | 11 | 0 | 0.35 | -2.05 | -1.70 | -1.93 | +nan | 818 |
| 20261227/01 | 9 | 1 | 2.15 | -0.94 | 1.21 | -0.74 | +0.50 | 820 |
| 20261227/02 | 10 | 0 | 0.54 | 0.11 | 0.66 | 0.31 | +nan | 821 |
| 20261227/03 | 11 | 2 | 0.69 | -8.19 | -7.49 | -7.92 | +0.50 | 843 |
| 20261227/04 | 11 | 1 | 0.34 | -1.40 | -1.06 | -1.27 | -0.00 | 808 |
| 20261227/04 | 10 | 1 | 0.15 | 0.87 | 1.02 | 0.92 | +0.50 | 805 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 6.49 | -59.98 | -53.49 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.00 | -50.98 | -33.98 |
| Will Trump veto the chip export bill? | 7.30 | -26.52 | -19.23 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.97 | -21.21 | -16.24 |
| Will PPI YoY be 5.2% or less in December? | 9.75 | -24.06 | -14.31 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 6.12 | -17.29 | -11.18 |
| Will Sheikh Hasina return to Bangladesh by March 31, 2027? | 1.60 | -12.11 | -10.50 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.06 | 16.58 | 25.64 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 5.49 | 23.82 | 29.30 |
| O/U 7.5 Rounds | 12.56 | 17.10 | 29.65 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 26.83 | 7.44 | 34.27 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 12.24 | 28.92 | 41.16 |