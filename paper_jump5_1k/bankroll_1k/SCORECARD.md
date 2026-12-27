# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 212 (182.6 h of data).
- **Reward:** $383.21 (pessimistic $161.08, optimistic $527.81).
- **Fill PnL** (marked to mid): $-267.91 on 891 fills, $15,459 traded.
- **Net:** $115.31, pessimistic $-106.83. That is about $15 per day (pessimistic $-14).
- **Hours with a positive net:** 120 of 212.

- **Open inventory now:** $805.18 across 39 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $90.12, pessimistic $-132.02. Inventory at liquidation $779.99 against $805.18 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +11.53% (pessimistic -10.68%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $47.34 (pessimistic $13.02, optimistic $43.31).
- **Fill PnL** (marked to mid): $-22.42 on 190 fills, $2,897 traded.
- **Net:** $24.92, pessimistic $-9.40. That is about $28 per day (pessimistic $-11).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261227/05 | 10 | 5 | 1.40 | -0.54 | 0.86 | -0.06 | -0.20 | 821 |
| 20261227/06 | 11 | 3 | 1.52 | -1.43 | 0.10 | -0.88 | +1.42 | 816 |
| 20261227/07 | 11 | 1 | 0.94 | -0.60 | 0.34 | -0.28 | -0.00 | 812 |
| 20261227/08 | 11 | 1 | 2.08 | 0.34 | 2.42 | 1.02 | -7.50 | 841 |
| 20261227/09 | 10 | 4 | 1.79 | -1.53 | 0.26 | -0.69 | -1.80 | 823 |
| 20261227/09 | 9 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 823 |
| 20261227/10 | 13 | 16 | 1.47 | -13.00 | -11.52 | -12.34 | -2.18 | 873 |
| 20261227/11 | 15 | 24 | 1.10 | 10.19 | 11.30 | 10.55 | -0.80 | 929 |
| 20261227/12 | 14 | 29 | 2.19 | 14.54 | 16.73 | 15.17 | +0.56 | 837 |
| 20261227/13 | 13 | 7 | 0.50 | -2.04 | -1.54 | -1.87 | +0.29 | 842 |
| 20261227/14 | 14 | 25 | 1.43 | 13.20 | 14.63 | 13.76 | +0.00 | 860 |
| 20261227/15 | 13 | 4 | 0.50 | -2.36 | -1.86 | -2.18 | +0.62 | 851 |
| 20261227/15 | 13 | 7 | 0.04 | -9.45 | -9.41 | -9.44 | +3.08 | 844 |
| 20261227/16 | 14 | 9 | 2.57 | -8.11 | -5.54 | -6.99 | +0.92 | 832 |
| 20261227/17 | 14 | 15 | 3.78 | -8.06 | -4.28 | -6.54 | -1.35 | 813 |
| 20261227/18 | 14 | 21 | 1.57 | 2.17 | 3.74 | 2.80 | -0.26 | 813 |
| 20261227/19 | 13 | 11 | 19.72 | -2.93 | 16.79 | 0.24 | -3.31 | 805 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 6.49 | -59.98 | -53.49 |
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 17.00 | -50.98 | -33.98 |
| Will Trump veto the chip export bill? | 7.30 | -26.52 | -19.23 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 4.62 | -20.88 | -16.26 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.97 | -21.21 | -16.24 |
| Will PPI YoY be 5.2% or less in December? | 9.75 | -24.06 | -14.31 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 6.12 | -17.29 | -11.18 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 11.06 | -0.25 | 10.81 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 24.38 | -8.65 | 15.73 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 9.06 | 16.58 | 25.64 |
| O/U 7.5 Rounds | 12.56 | 17.10 | 29.65 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 26.88 | 8.16 | 35.04 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 12.24 | 28.92 | 41.16 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 7.19 | 41.02 | 48.22 |