# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $343.02 (pessimistic $142.24, optimistic $514.93).
- **Fill PnL** (marked to mid): $-388.34 on 789 fills, $17,240 traded.
- **Net:** $-45.32, pessimistic $-246.10. That is about $-24 per day (pessimistic $-131).
- **Hours with a positive net:** 23 of 45.

- **Open inventory now:** $885.33 across 26 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-96.66, pessimistic $-297.44. Inventory at liquidation $833.99 against $885.33 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = -2.27% (pessimistic -12.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 28 markets with about $3,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $189.55 (pessimistic $79.93, optimistic $286.18).
- **Fill PnL** (marked to mid): $-243.15 on 379 fills, $8,762 traded.
- **Net:** $-53.60, pessimistic $-163.22. That is about $-53 per day (pessimistic $-162).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 15 | 10 | 6.63 | -1.57 | 5.06 | 1.14 | -1.00 | 62 |
| 20261221/17 | 16 | 9 | 8.28 | -11.38 | -3.10 | -7.55 | -8.48 | 102 |
| 20261221/18 | 15 | 10 | 5.56 | -16.92 | -11.36 | -14.69 | +0.59 | 380 |
| 20261221/19 | 15 | 41 | 5.28 | 51.41 | 56.69 | 53.37 | +0.02 | 400 |
| 20261221/20 | 17 | 30 | 8.25 | -14.24 | -5.99 | -10.89 | +0.23 | 660 |
| 20261221/23 | 16 | 7 | 7.37 | -12.19 | -4.82 | -9.37 | -0.51 | 607 |
| 20261222/00 | 17 | 14 | 6.82 | -28.11 | -21.29 | -25.46 | -2.02 | 652 |
| 20261222/01 | 19 | 23 | 7.84 | -1.20 | 6.64 | 1.80 | -0.76 | 720 |
| 20261222/02 | 19 | 9 | 5.37 | -10.68 | -5.31 | -8.60 | +0.85 | 723 |
| 20261222/03 | 20 | 16 | 6.42 | 5.63 | 12.05 | 8.41 | -0.91 | 646 |
| 20261222/04 | 25 | 9 | 5.82 | -3.04 | 2.78 | -0.74 | -3.03 | 818 |
| 20261222/05 | 23 | 32 | 7.94 | 5.97 | 13.91 | 9.25 | -4.50 | 968 |
| 20261222/06 | 21 | 13 | 9.60 | 18.24 | 27.84 | 22.57 | +0.43 | 897 |
| 20261222/07 | 21 | 12 | 7.91 | -41.75 | -33.84 | -38.62 | -2.36 | 745 |
| 20261222/08 | 24 | 22 | 6.88 | -16.54 | -9.66 | -13.97 | +0.00 | 756 |
| 20261222/09 | 24 | 4 | 5.63 | 1.71 | 7.34 | 3.85 | -0.19 | 770 |
| 20261222/10 | 23 | 10 | 7.05 | -25.82 | -18.77 | -23.03 | -1.59 | 726 |
| 20261222/11 | 22 | 45 | 7.84 | -15.69 | -7.85 | -12.55 | +0.06 | 877 |
| 20261222/12 | 25 | 15 | 8.38 | 5.70 | 14.09 | 8.93 | -1.08 | 912 |
| 20261222/13 | 24 | 49 | 10.12 | -38.34 | -28.22 | -33.70 | -0.85 | 888 |
| 20261222/14 | 24 | 30 | 8.47 | 3.60 | 12.07 | 6.96 | -0.20 | 1,038 |
| 20261222/15 | 24 | 7 | 4.81 | 4.01 | 8.82 | 6.06 | -0.66 | 1,009 |
| 20261222/16 | 25 | 44 | 7.17 | 0.56 | 7.73 | 3.62 | -0.41 | 820 |
| 20261222/17 | 29 | 20 | 13.78 | -21.03 | -7.25 | -14.97 | -0.42 | 880 |
| 20261222/18 | 31 | 23 | 14.90 | -27.86 | -12.97 | -21.58 | +0.17 | 695 |
| 20261222/19 | 30 | 25 | 13.48 | -39.30 | -25.82 | -33.49 | -3.29 | 605 |
| 20261222/20 | 31 | 15 | 7.71 | 0.41 | 8.12 | 3.38 | +0.01 | 606 |
| 20261222/21 | 29 | 13 | 6.74 | -1.41 | 5.32 | 1.22 | -0.38 | 591 |
| 20261222/22 | 28 | 27 | 7.81 | 12.61 | 20.42 | 16.02 | -1.62 | 782 |
| 20261222/23 | 29 | 48 | 8.97 | -6.49 | 2.49 | -2.14 | -0.55 | 978 |
| 20261223/00 | 32 | 24 | 7.93 | 4.42 | 12.35 | 7.63 | -0.18 | 1,084 |
| 20261223/01 | 30 | 19 | 7.01 | -43.50 | -36.49 | -40.64 | -0.73 | 868 |
| 20261223/02 | 30 | 14 | 3.41 | 0.90 | 4.31 | 2.21 | -0.19 | 885 |
| 20261223/03 | 31 | 2 | 3.03 | -8.33 | -5.30 | -7.01 | -7.25 | 876 |
| 20261223/04 | 31 | 17 | 7.68 | 28.28 | 35.95 | 31.40 | -0.73 | 806 |
| 20261223/05 | 28 | 6 | 8.49 | -23.57 | -15.09 | -20.22 | -0.80 | 912 |
| 20261223/06 | 30 | 11 | 8.81 | -47.58 | -38.77 | -43.78 | -2.44 | 809 |
| 20261223/07 | 29 | 13 | 6.04 | -0.05 | 5.98 | 2.34 | -1.04 | 850 |
| 20261223/08 | 30 | 7 | 9.46 | 19.04 | 28.50 | 23.26 | -0.23 | 822 |
| 20261223/09 | 30 | 6 | 5.92 | -1.06 | 4.86 | 1.36 | +0.22 | 862 |
| 20261223/10 | 33 | 3 | 7.75 | -11.02 | -3.27 | -7.48 | -2.33 | 886 |
| 20261223/11 | 30 | 10 | 7.53 | -8.71 | -1.19 | -5.74 | -3.79 | 892 |
| 20261223/12 | 30 | 6 | 8.69 | -33.42 | -24.73 | -29.74 | -4.97 | 927 |
| 20261223/13 | 28 | 10 | 6.43 | 3.03 | 9.46 | 5.47 | -8.27 | 902 |
| 20261223/14 | 28 | 9 | 6.01 | -43.06 | -37.05 | -40.39 | +0.71 | 885 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 1.19 | -42.91 | -41.72 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.27 | -45.63 | -30.36 |
| Will Variational launch a token by December 31, 2026? | 5.03 | -32.71 | -27.69 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 7.80 | -30.56 | -22.76 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 8.55 | -22.53 | -13.97 |
| Will Thinking Machines Lab be acquired or acquihired before 2028? | 1.71 | -14.04 | -12.34 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between 0.1% and 0.3%? | 3.56 | -15.00 | -11.44 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.63 | -13.00 | -11.37 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 13.59 | -3.81 | 9.78 |
| Liu Guoliang purged by March 31, 2027? | 3.49 | 6.34 | 9.83 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 10.01 | 2.00 | 12.01 |
| Will OpenAI have the best AI model at the end of December 2026? | 5.47 | 6.66 | 12.13 |
| O/U 7.5 Rounds | 18.01 | -0.74 | 17.27 |
| Will 4 Jensen Huang affairs be reported by December 31? | 10.53 | 8.66 | 19.18 |
| Will Spider-Man die in Avengers: Doomsday? | 1.10 | 21.94 | 23.04 |
| Will Anthropic have the best AI model at the end of December 2026? | 4.26 | 26.67 | 30.93 |