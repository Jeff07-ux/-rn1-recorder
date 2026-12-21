# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 64 (54.8 h of data).
- **Reward:** $770.36 (pessimistic $348.20, optimistic $1,118.83).
- **Fill PnL** (marked to mid): $-386.32 on 932 fills, $15,931 traded.
- **Net:** $384.04, pessimistic $-38.11. That is about $168 per day (pessimistic $-17).
- **Hours with a positive net:** 41 of 64.

- **Open inventory now:** $4,043.31 across 90 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $173.22, pessimistic $-248.93. Inventory at liquidation $3,832.49 against $4,043.31 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +7.68% (pessimistic -0.76%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 36 markets with about $3,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $204.54 (pessimistic $88.93, optimistic $291.69).
- **Fill PnL** (marked to mid): $-20.02 on 273 fills, $4,294 traded.
- **Net:** $184.51, pessimistic $68.91. That is about $218 per day (pessimistic $81).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/10 | 44 | 31 | 16.90 | -11.31 | 5.59 | -4.54 | -3.36 | 2,004 |
| 20261219/10 | 40 | 22 | 6.38 | 6.39 | 12.77 | 9.23 | -3.53 | 2,006 |
| 20261219/11 | 41 | 27 | 24.68 | -34.52 | -9.85 | -23.84 | -2.84 | 2,205 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -43.69 | -33.73 |
| Taylor Swift pregnant by June 30, 2027? | 7.15 | -34.45 | -27.30 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.48 | -32.00 | -24.52 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 3.47 | -27.77 | -24.30 |
| Will Canada's monthly inflation be -0.4% or higher in December? | 5.69 | -29.33 | -23.64 |
| Democratic 2028 presidential odds 66-68% on December 25? | 0.52 | -14.71 | -14.19 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 4.11 | -16.90 | -12.79 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.30 | -12.50 | -10.20 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 9.08 | 8.40 | 17.47 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 4.01 | 14.70 | 18.71 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 17.23 | 2.64 | 19.87 |
| Will India’s Unemployment Rate increase in December? | 17.40 | 2.62 | 20.02 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 20.89 | -0.24 | 20.66 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 10.35 | 14.31 | 24.66 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 5.93 | 26.20 | 32.13 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |