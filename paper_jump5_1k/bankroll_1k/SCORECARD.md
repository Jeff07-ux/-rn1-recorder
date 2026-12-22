# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 61 (52.4 h of data).
- **Reward:** $161.13 (pessimistic $75.98, optimistic $224.83).
- **Fill PnL** (marked to mid): $-66.26 on 267 fills, $4,528 traded.
- **Net:** $94.87, pessimistic $9.72. That is about $43 per day (pessimistic $4).
- **Hours with a positive net:** 38 of 61.

- **Open inventory now:** $820.87 across 20 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $67.64, pessimistic $-17.51. Inventory at liquidation $793.64 against $820.87 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +9.49% (pessimistic +0.97%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $42.11 (pessimistic $19.23, optimistic $62.03).
- **Fill PnL** (marked to mid): $21.31 on 124 fills, $2,002 traded.
- **Net:** $63.42, pessimistic $40.54. That is about $73 per day (pessimistic $46).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/01 | 5 | 4 | 4.14 | 7.90 | 12.04 | 9.85 | -1.32 | 664 |
| 20261220/02 | 4 | 0 | 1.61 | 1.52 | 3.13 | 2.33 | +nan | 666 |
| 20261220/02 | 4 | 0 | 0.01 | 0.00 | 0.01 | 0.01 | +nan | 666 |
| 20261220/03 | 4 | 1 | 1.30 | -1.40 | -0.10 | -0.82 | -4.00 | 692 |
| 20261220/04 | 7 | 10 | 1.28 | 1.87 | 3.15 | 2.41 | -2.81 | 797 |
| 20261220/05 | 7 | 5 | 3.14 | 2.61 | 5.75 | 3.98 | -0.00 | 729 |
| 20261220/06 | 4 | 13 | 3.56 | -6.87 | -3.31 | -5.25 | -2.96 | 705 |
| 20261220/07 | 5 | 0 | 2.44 | -4.39 | -1.95 | -3.30 | +nan | 700 |
| 20261220/08 | 4 | 0 | 0.90 | 0.19 | 1.09 | 0.56 | +nan | 701 |
| 20261220/08 | 4 | 2 | 1.91 | -2.88 | -0.97 | -2.04 | -2.00 | 731 |
| 20261220/09 | 5 | 2 | 4.84 | -17.61 | -12.77 | -15.62 | +0.02 | 780 |
| 20261220/10 | 6 | 1 | 7.48 | -4.32 | 3.16 | -0.49 | +0.35 | 776 |
| 20261220/11 | 7 | 7 | 4.17 | 7.46 | 11.63 | 9.09 | -3.36 | 893 |
| 20261220/12 | 6 | 4 | 3.42 | -5.24 | -1.81 | -3.77 | -1.25 | 871 |
| 20261220/13 | 6 | 5 | 1.02 | -8.61 | -7.59 | -8.21 | +2.75 | 858 |
| 20261220/17 | 4 | 0 | 0.14 | 1.41 | 1.55 | 1.47 | +nan | 859 |
| 20261220/18 | 4 | 4 | 3.08 | 3.37 | 6.44 | 5.37 | -1.78 | 857 |
| 20261220/19 | 2 | 1 | 0.87 | 27.51 | 28.38 | 27.94 | -2.00 | 819 |
| 20261220/20 | 4 | 2 | 3.48 | -34.25 | -30.77 | -32.27 | -0.50 | 844 |
| 20261220/21 | 3 | 5 | 1.95 | -8.23 | -6.28 | -7.44 | +0.52 | 812 |
| 20261220/22 | 5 | 9 | 2.24 | -31.45 | -29.21 | -30.35 | -1.96 | 785 |
| 20261220/23 | 5 | 0 | 1.14 | -7.93 | -6.79 | -7.39 | +nan | 777 |
| 20261220/23 | 5 | 4 | 4.13 | -15.10 | -10.97 | -12.78 | -8.88 | 835 |
| 20261221/00 | 4 | 7 | 2.51 | 18.12 | 20.62 | 19.19 | +0.97 | 711 |
| 20261221/01 | 3 | 3 | 2.70 | 4.24 | 6.94 | 5.60 | -0.39 | 667 |
| 20261221/02 | 7 | 3 | 2.27 | -10.08 | -7.81 | -9.20 | -1.32 | 694 |
| 20261221/03 | 8 | 10 | 2.93 | -3.24 | -0.31 | -1.90 | -4.59 | 719 |
| 20261221/04 | 5 | 7 | 2.39 | -3.42 | -1.03 | -2.22 | -4.62 | 698 |
| 20261221/04 | 6 | 2 | 0.97 | -2.32 | -1.35 | -1.86 | -1.00 | 741 |
| 20261221/05 | 7 | 15 | 3.97 | 12.70 | 16.67 | 14.48 | -1.40 | 698 |
| 20261221/06 | 9 | 24 | 4.56 | -33.32 | -28.77 | -31.17 | -4.85 | 919 |
| 20261221/07 | 4 | 11 | 2.43 | 7.03 | 9.46 | 8.28 | -3.46 | 881 |
| 20261221/08 | 5 | 12 | 3.06 | 1.22 | 4.28 | 2.79 | -2.69 | 964 |
| 20261221/09 | 5 | 4 | 3.67 | 1.54 | 5.21 | 3.35 | +0.66 | 940 |
| 20261221/10 | 4 | 0 | 0.25 | 1.61 | 1.86 | 1.73 | +nan | 942 |
| 20261221/10 | 6 | 14 | 2.00 | 2.20 | 4.20 | 3.08 | -2.09 | 993 |
| 20261221/11 | 3 | 0 | 0.49 | 2.74 | 3.23 | 2.95 | +nan | 996 |
| 20261221/12 | 4 | 2 | 0.95 | 1.90 | 2.85 | 2.29 | -1.25 | 855 |
| 20261221/13 | 4 | 0 | 0.82 | 0.00 | 0.82 | 0.37 | +nan | 855 |
| 20261221/14 | 5 | 3 | 1.00 | -0.88 | 0.12 | -0.45 | -5.00 | 843 |
| 20261221/15 | 3 | 1 | 1.35 | 1.02 | 2.36 | 1.55 | -12.00 | 804 |
| 20261221/15 | 3 | 0 | 0.44 | 0.00 | 0.44 | 0.18 | +nan | 804 |
| 20261221/16 | 5 | 0 | 1.07 | -2.62 | -1.55 | -2.20 | +nan | 801 |
| 20261221/17 | 6 | 0 | 0.77 | -2.25 | -1.48 | -1.93 | +nan | 799 |
| 20261221/18 | 8 | 0 | 0.88 | 30.27 | 31.15 | 30.58 | +nan | 829 |
| 20261221/19 | 6 | 7 | 1.19 | 2.20 | 3.39 | 2.67 | -0.21 | 838 |
| 20261221/20 | 5 | 4 | 1.29 | 2.49 | 3.78 | 3.00 | -2.91 | 850 |
| 20261221/23 | 8 | 2 | 0.68 | 8.28 | 8.96 | 8.56 | -2.35 | 821 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.06 | -20.24 | -16.18 |
| Teyonah Parris as Monica Rambeau? | 2.26 | -12.56 | -10.29 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.92 | -9.14 | -6.22 |
| Will the median home value in the US be less than $403,000 on December 31? | 7.63 | -11.83 | -4.20 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -5.50 | -3.83 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 6.11 | -8.27 | -2.16 |
| Will India’s Unemployment Rate increase in December? | 1.89 | -3.35 | -1.46 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.15 | -0.08 | 6.07 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 9.44 | 2.02 | 11.46 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 5.90 | 14.20 | 20.11 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 8.26 | 14.67 | 22.93 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.92 | 28.44 | 36.36 |