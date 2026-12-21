# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 67 (57.8 h of data).
- **Reward:** $799.90 (pessimistic $362.10, optimistic $1,163.62).
- **Fill PnL** (marked to mid): $-497.01 on 989 fills, $16,915 traded.
- **Net:** $302.89, pessimistic $-134.91. That is about $126 per day (pessimistic $-56).
- **Hours with a positive net:** 42 of 67.

- **Open inventory now:** $4,356.87 across 91 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $106.99, pessimistic $-330.81. Inventory at liquidation $4,160.97 against $4,356.87 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +6.06% (pessimistic -2.70%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 35 markets with about $3,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $215.06 (pessimistic $94.57, optimistic $305.74).
- **Fill PnL** (marked to mid): $-121.27 on 288 fills, $4,713 traded.
- **Net:** $93.79, pessimistic $-26.70. That is about $108 per day (pessimistic $-31).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/12 | 40 | 29 | 23.35 | 1.21 | 24.55 | 11.83 | -4.11 | 2,366 |
| 20261219/13 | 36 | 21 | 13.51 | -17.98 | -4.46 | -12.04 | -4.16 | 2,284 |
| 20261219/14 | 36 | 4 | 11.06 | -0.67 | 10.39 | 3.90 | -2.01 | 2,451 |
| 20261219/15 | 37 | 10 | 15.62 | 1.59 | 17.21 | 8.36 | -1.00 | 2,416 |
| 20261219/16 | 37 | 2 | 2.47 | -4.92 | -2.45 | -3.89 | -3.30 | 2,421 |
| 20261219/16 | 41 | 16 | 12.51 | -1.63 | 10.88 | 3.93 | -3.30 | 2,499 |
| 20261219/17 | 41 | 20 | 20.21 | -1.58 | 18.63 | 7.37 | -4.94 | 2,709 |
| 20261219/18 | 38 | 8 | 12.45 | -1.36 | 11.09 | 3.83 | +0.83 | 2,799 |
| 20261219/19 | 39 | 9 | 10.51 | 2.00 | 12.51 | 6.18 | -6.09 | 2,964 |
| 20261219/20 | 35 | 2 | 13.30 | 33.67 | 46.98 | 40.29 | +0.18 | 2,989 |
| 20261219/21 | 37 | 4 | 9.77 | 8.78 | 18.55 | 13.23 | +0.39 | 3,037 |
| 20261219/21 | 29 | 7 | 5.38 | 5.69 | 11.07 | 8.07 | -4.53 | 3,055 |
| 20261219/22 | 39 | 7 | 13.93 | -27.04 | -13.12 | -20.34 | -11.60 | 3,015 |
| 20261219/23 | 36 | 1 | 10.43 | -5.40 | 5.02 | -0.55 | +0.50 | 3,022 |
| 20261220/00 | 38 | 10 | 10.26 | -20.70 | -10.44 | -15.90 | -0.92 | 3,179 |
| 20261220/01 | 39 | 17 | 12.26 | 2.51 | 14.77 | 8.05 | -5.88 | 3,231 |
| 20261220/02 | 38 | 25 | 11.47 | 4.96 | 16.43 | 9.90 | -6.16 | 3,270 |
| 20261220/02 | 34 | 0 | 0.08 | -6.91 | -6.83 | -6.88 | +nan | 3,264 |
| 20261220/03 | 39 | 11 | 8.45 | -11.84 | -3.38 | -8.28 | -3.08 | 3,266 |
| 20261220/04 | 35 | 16 | 7.99 | -19.73 | -11.74 | -15.89 | -2.57 | 3,436 |
| 20261220/05 | 43 | 18 | 9.23 | 4.07 | 13.29 | 8.16 | -1.50 | 3,384 |
| 20261220/06 | 39 | 30 | 9.16 | 5.26 | 14.42 | 9.37 | -2.41 | 3,435 |
| 20261220/07 | 39 | 5 | 7.07 | -11.01 | -3.94 | -8.00 | -1.50 | 3,475 |
| 20261220/08 | 34 | 7 | 2.79 | -3.70 | -0.91 | -2.56 | -4.12 | 3,508 |
| 20261220/08 | 34 | 6 | 3.94 | 28.68 | 32.62 | 30.40 | -4.57 | 3,593 |
| 20261220/09 | 35 | 8 | 14.21 | -14.14 | 0.07 | -7.85 | -1.41 | 3,551 |
| 20261220/10 | 40 | 6 | 19.17 | 14.71 | 33.87 | 22.86 | -0.77 | 3,484 |
| 20261220/11 | 39 | 14 | 15.90 | -10.26 | 5.64 | -4.18 | -1.54 | 3,622 |
| 20261220/12 | 34 | 20 | 11.09 | -45.11 | -34.02 | -39.71 | -4.86 | 3,711 |
| 20261220/13 | 38 | 14 | 7.20 | 2.52 | 9.72 | 5.48 | -5.05 | 3,813 |
| 20261220/17 | 31 | 1 | 1.14 | 3.31 | 4.45 | 3.79 | +0.00 | 3,815 |
| 20261220/18 | 33 | 13 | 6.65 | -35.90 | -29.25 | -33.16 | -5.60 | 3,810 |
| 20261220/19 | 26 | 1 | 8.90 | 14.40 | 23.30 | 18.09 | -0.50 | 3,830 |
| 20261220/20 | 34 | 6 | 11.59 | -25.24 | -13.65 | -19.36 | -1.88 | 3,825 |
| 20261220/21 | 33 | 10 | 6.21 | 6.27 | 12.48 | 8.97 | +0.51 | 3,862 |
| 20261220/22 | 37 | 16 | 10.49 | 13.10 | 23.58 | 17.91 | -4.29 | 3,841 |
| 20261220/23 | 30 | 1 | 3.23 | -3.78 | -0.55 | -2.31 | +2.50 | 3,848 |
| 20261220/23 | 33 | 18 | 8.13 | 25.69 | 33.82 | 29.52 | -1.96 | 3,961 |
| 20261221/00 | 36 | 7 | 10.97 | -2.20 | 8.77 | 2.11 | -3.81 | 4,008 |
| 20261221/01 | 36 | 18 | 12.48 | 3.95 | 16.43 | 9.36 | -0.89 | 3,940 |
| 20261221/02 | 39 | 11 | 8.22 | -3.81 | 4.41 | -0.52 | -0.14 | 4,054 |
| 20261221/03 | 37 | 23 | 7.03 | -17.09 | -10.07 | -14.05 | -4.87 | 4,138 |
| 20261221/04 | 37 | 19 | 6.39 | 19.15 | 25.54 | 22.07 | -2.55 | 4,032 |
| 20261221/04 | 38 | 4 | 3.22 | -2.67 | 0.55 | -1.29 | +0.59 | 4,040 |
| 20261221/05 | 36 | 15 | 9.40 | 17.83 | 27.23 | 21.98 | -1.40 | 4,043 |
| 20261221/06 | 38 | 24 | 10.76 | -71.37 | -60.61 | -66.21 | -3.81 | 4,255 |
| 20261221/07 | 33 | 17 | 9.76 | -2.92 | 6.84 | 1.67 | -3.51 | 4,194 |
| 20261221/08 | 35 | 16 | 9.03 | -36.41 | -27.38 | -32.26 | -3.44 | 4,357 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -44.25 | -34.30 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 3.56 | -31.03 | -27.47 |
| Taylor Swift pregnant by June 30, 2027? | 7.21 | -34.45 | -27.24 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.48 | -32.00 | -24.52 |
| Will Canada's monthly inflation be -0.4% or higher in December? | 5.69 | -29.33 | -23.64 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 2.18 | -16.87 | -14.69 |
| Democratic 2028 presidential odds 66-68% on December 25? | 1.86 | -14.77 | -12.91 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 4.11 | -16.90 | -12.79 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 19.16 | -0.84 | 18.32 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 4.01 | 14.70 | 18.71 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 7.04 | 12.56 | 19.61 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 17.23 | 2.64 | 19.87 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 21.46 | 0.01 | 21.47 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 10.35 | 14.31 | 24.66 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 5.93 | 26.20 | 32.13 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |