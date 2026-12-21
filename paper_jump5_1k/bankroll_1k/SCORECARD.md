# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 48 (40.7 h of data).
- **Reward:** $148.22 (pessimistic $70.69, optimistic $204.98).
- **Fill PnL** (marked to mid): $-111.62 on 234 fills, $4,010 traded.
- **Net:** $36.60, pessimistic $-40.93. That is about $22 per day (pessimistic $-24).
- **Hours with a positive net:** 27 of 48.

- **Open inventory now:** $942.01 across 20 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $2.98, pessimistic $-74.55. Inventory at liquidation $908.39 against $942.01 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +3.66% (pessimistic -4.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $64.83 (pessimistic $31.56, optimistic $88.30).
- **Fill PnL** (marked to mid): $-81.31 on 140 fills, $2,305 traded.
- **Net:** $-16.48, pessimistic $-49.74. That is about $-19 per day (pessimistic $-58).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 10 | 3 | 4.79 | -10.50 | -5.71 | -8.57 | -2.88 | 147 |
| 20261219/15 | 9 | 4 | 8.05 | 3.55 | 11.60 | 7.64 | +1.52 | 225 |
| 20261219/16 | 8 | 0 | 0.61 | 6.27 | 6.87 | 6.55 | +nan | 231 |
| 20261219/16 | 9 | 12 | 4.53 | -6.65 | -2.11 | -4.52 | -2.75 | 263 |
| 20261219/17 | 9 | 16 | 8.79 | -3.64 | 5.15 | 0.37 | -5.46 | 471 |
| 20261219/18 | 6 | 8 | 4.61 | 6.77 | 11.38 | 8.83 | +0.54 | 655 |
| 20261219/19 | 7 | 4 | 2.86 | -22.25 | -19.39 | -21.07 | -1.23 | 665 |
| 20261219/20 | 7 | 0 | 7.29 | 18.31 | 25.61 | 22.13 | +nan | 683 |
| 20261219/21 | 7 | 3 | 5.17 | 2.73 | 7.89 | 5.15 | +0.41 | 725 |
| 20261219/21 | 4 | 1 | 2.27 | -2.11 | 0.16 | -1.01 | -0.50 | 724 |
| 20261219/22 | 4 | 6 | 3.05 | 2.98 | 6.03 | 4.64 | -17.60 | 675 |
| 20261219/23 | 4 | 0 | 3.32 | -6.72 | -3.40 | -4.93 | +nan | 668 |
| 20261220/00 | 3 | 0 | 2.91 | 0.00 | 2.91 | 1.52 | +nan | 668 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man die in Avengers: Doomsday? | 19.76 | -58.83 | -39.07 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.47 | -19.08 | -15.61 |
| Teyonah Parris as Monica Rambeau? | 2.26 | -12.56 | -10.29 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.51 | -14.32 | -6.81 |
| Will PPI YoY be 5.2% or less in December? | 4.45 | -10.20 | -5.75 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.22 | -6.69 | -4.47 |
| Will the median home value in the US be less than $403,000 on December 31? | 7.63 | -11.83 | -4.20 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -5.50 | -3.83 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 4.40 | 0.00 | 4.40 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.15 | -0.08 | 6.07 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 8.52 | 4.96 | 13.48 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 5.25 | 9.15 | 14.39 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 5.90 | 14.20 | 20.11 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |