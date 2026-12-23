# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $2,500, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $534.90 (pessimistic $218.30, optimistic $795.80).
- **Fill PnL** (marked to mid): $-532.65 on 992 fills, $23,205 traded.
- **Net:** $2.25, pessimistic $-314.34. That is about $1 per day (pessimistic $-167).
- **Hours with a positive net:** 26 of 45.

- **Open inventory now:** $2,042.14 across 49 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-106.57, pessimistic $-423.16. Inventory at liquidation $1,933.32 against $2,042.14 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +0.05% (pessimistic -6.29%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 60 markets with about $6,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $308.63 (pessimistic $126.87, optimistic $450.53).
- **Fill PnL** (marked to mid): $-324.75 on 511 fills, $12,145 traded.
- **Net:** $-16.11, pessimistic $-197.88. That is about $-16 per day (pessimistic $-197).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 38 | 11 | 8.74 | -1.32 | 7.42 | 2.19 | -0.69 | 152 |
| 20261221/17 | 38 | 16 | 11.46 | -15.06 | -3.60 | -9.92 | -3.88 | 344 |
| 20261221/18 | 36 | 21 | 8.22 | -80.16 | -71.94 | -76.89 | -0.10 | 907 |
| 20261221/19 | 38 | 21 | 7.82 | 31.92 | 39.74 | 34.98 | -0.29 | 739 |
| 20261221/20 | 38 | 12 | 10.02 | -4.48 | 5.54 | -0.47 | -2.47 | 845 |
| 20261221/23 | 36 | 8 | 8.80 | -42.24 | -33.44 | -38.90 | -0.51 | 831 |
| 20261222/00 | 40 | 21 | 9.05 | -32.16 | -23.11 | -28.61 | -1.29 | 843 |
| 20261222/01 | 40 | 22 | 10.95 | 4.60 | 15.55 | 9.04 | -1.03 | 906 |
| 20261222/02 | 39 | 20 | 7.75 | -33.36 | -25.62 | -30.33 | -2.37 | 965 |
| 20261222/03 | 42 | 23 | 9.04 | 2.47 | 11.51 | 6.30 | -0.79 | 978 |
| 20261222/04 | 46 | 18 | 8.64 | 8.09 | 16.73 | 11.56 | -2.42 | 1,124 |
| 20261222/05 | 46 | 39 | 13.26 | -9.68 | 3.58 | -4.36 | -2.70 | 1,431 |
| 20261222/06 | 41 | 17 | 13.21 | 12.91 | 26.11 | 18.60 | -0.03 | 1,306 |
| 20261222/07 | 41 | 15 | 11.49 | -13.15 | -1.67 | -8.62 | -2.14 | 1,297 |
| 20261222/08 | 44 | 22 | 10.84 | -9.56 | 1.28 | -5.44 | -0.41 | 1,362 |
| 20261222/09 | 43 | 10 | 9.21 | 7.07 | 16.28 | 10.52 | +0.12 | 1,393 |
| 20261222/10 | 43 | 40 | 12.62 | 20.44 | 33.06 | 25.42 | -0.35 | 1,701 |
| 20261222/11 | 40 | 28 | 13.20 | -18.74 | -5.54 | -13.70 | -0.28 | 1,842 |
| 20261222/12 | 40 | 20 | 16.98 | -12.36 | 4.62 | -5.30 | -1.50 | 1,855 |
| 20261222/13 | 43 | 65 | 14.71 | -38.42 | -23.71 | -31.80 | -1.23 | 2,080 |
| 20261222/14 | 43 | 32 | 10.27 | 15.29 | 25.56 | 19.28 | +0.07 | 1,845 |
| 20261222/15 | 47 | 25 | 7.33 | -21.33 | -14.00 | -18.40 | -1.71 | 1,870 |
| 20261222/16 | 53 | 45 | 15.75 | -20.62 | -4.87 | -14.14 | -0.83 | 2,127 |
| 20261222/17 | 58 | 29 | 23.14 | -23.18 | -0.04 | -12.84 | -0.50 | 2,304 |
| 20261222/18 | 59 | 40 | 19.37 | -32.21 | -12.84 | -24.28 | -0.80 | 2,019 |
| 20261222/19 | 57 | 41 | 19.24 | -36.38 | -17.14 | -27.91 | -3.14 | 1,959 |
| 20261222/20 | 55 | 24 | 13.44 | 19.25 | 32.69 | 24.87 | +0.07 | 1,862 |
| 20261222/21 | 56 | 18 | 11.18 | 3.34 | 14.52 | 7.72 | -0.44 | 1,692 |
| 20261222/22 | 55 | 29 | 11.12 | 3.62 | 14.74 | 8.26 | -2.24 | 1,670 |
| 20261222/23 | 56 | 26 | 14.24 | -10.10 | 4.15 | -3.54 | -0.89 | 1,627 |
| 20261223/00 | 56 | 15 | 11.55 | -5.61 | 5.93 | -0.89 | +0.17 | 1,798 |
| 20261223/01 | 57 | 23 | 12.56 | -58.16 | -45.60 | -52.94 | -2.63 | 2,090 |
| 20261223/02 | 58 | 15 | 5.84 | 1.06 | 6.90 | 3.34 | +0.18 | 2,033 |
| 20261223/03 | 57 | 2 | 3.51 | -0.98 | 2.53 | 0.42 | -7.25 | 2,031 |
| 20261223/04 | 58 | 16 | 11.88 | 44.63 | 56.51 | 49.31 | -0.73 | 1,817 |
| 20261223/05 | 55 | 29 | 18.87 | -56.73 | -37.86 | -50.33 | -1.56 | 2,237 |
| 20261223/06 | 54 | 30 | 18.99 | -64.68 | -45.69 | -56.59 | -2.29 | 1,974 |
| 20261223/07 | 55 | 9 | 10.87 | -28.46 | -17.60 | -24.10 | -2.72 | 1,689 |
| 20261223/08 | 56 | 12 | 13.39 | 43.69 | 57.08 | 49.41 | -0.45 | 1,569 |
| 20261223/09 | 57 | 11 | 11.26 | -3.45 | 7.81 | 1.12 | -0.68 | 1,634 |
| 20261223/10 | 63 | 11 | 11.70 | 7.18 | 18.88 | 11.80 | -2.31 | 1,550 |
| 20261223/11 | 60 | 11 | 11.96 | -2.74 | 9.22 | 1.95 | -5.09 | 1,541 |
| 20261223/12 | 61 | 12 | 11.82 | -16.52 | -4.70 | -11.76 | -1.51 | 1,618 |
| 20261223/13 | 58 | 8 | 11.87 | -2.47 | 9.40 | 2.25 | -11.81 | 1,692 |
| 20261223/14 | 60 | 30 | 7.75 | -63.89 | -56.15 | -60.59 | -1.34 | 2,042 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic have the best AI model at the end of December 2026? | 0.31 | -57.86 | -57.55 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.21 | -46.85 | -34.64 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.27 | -45.63 | -30.36 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 2.75 | -20.11 | -17.36 |
| Will the average Ornn H100 rental price in January 2027 be above $2.70? | 8.99 | -24.26 | -15.27 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 10.16 | -23.96 | -13.80 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.81 | -22.53 | -13.72 |
| Will Trump veto the chip export bill? | 9.59 | -22.08 | -12.49 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 12.11 | 0.00 | 12.11 |
| Will 4 Jensen Huang affairs be reported by December 31? | 11.93 | 3.57 | 15.49 |
| Will the chopsticks catch the Starship for SpaceX Starship Flight Test 16? | 7.16 | 8.51 | 15.67 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 20.10 | -3.38 | 16.72 |
| O/U 7.5 Rounds | 18.95 | -0.74 | 18.21 |
| Will Spider-Man die in Avengers: Doomsday? | 1.10 | 21.94 | 23.04 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 38.98 | -8.75 | 30.22 |
| Will Variational launch a token by December 31, 2026? | 10.70 | 33.25 | 43.95 |