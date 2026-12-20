# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 54 (46.6 h of data).
- **Reward:** $690.82 (pessimistic $313.60, optimistic $1,000.89).
- **Fill PnL** (marked to mid): $-436.49 on 800 fills, $13,773 traded.
- **Net:** $254.33, pessimistic $-122.89. That is about $131 per day (pessimistic $-63).
- **Hours with a positive net:** 33 of 54.

- **Open inventory now:** $3,862.17 across 84 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-8.47, pessimistic $-385.69. Inventory at liquidation $3,599.37 against $3,862.17 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +5.09% (pessimistic -2.46%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 33 markets with about $3,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $214.48 (pessimistic $95.06, optimistic $317.78).
- **Fill PnL** (marked to mid): $-144.60 on 253 fills, $4,127 traded.
- **Net:** $69.88, pessimistic $-49.53. That is about $81 per day (pessimistic $-58).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/01 | 44 | 24 | 21.06 | -34.16 | -13.10 | -23.55 | -2.87 | 755 |
| 20261219/02 | 47 | 41 | 25.65 | -49.36 | -23.71 | -36.89 | -5.48 | 1,021 |
| 20261219/03 | 43 | 13 | 21.03 | -8.88 | 12.16 | 2.34 | -1.58 | 1,020 |
| 20261219/04 | 47 | 5 | 17.92 | -26.47 | -8.55 | -18.45 | -5.50 | 1,012 |
| 20261219/05 | 44 | 7 | 5.52 | -7.36 | -1.84 | -5.15 | -1.67 | 1,072 |
| 20261219/05 | 43 | 3 | 9.48 | -8.25 | 1.24 | -4.32 | -6.14 | 1,078 |
| 20261219/06 | 44 | 29 | 15.85 | -43.57 | -27.71 | -36.94 | -3.82 | 1,253 |
| 20261219/07 | 41 | 23 | 16.38 | -52.63 | -36.25 | -45.38 | -3.02 | 1,391 |
| 20261219/08 | 44 | 24 | 18.19 | 27.50 | 45.69 | 35.09 | -0.36 | 1,379 |
| 20261219/09 | 46 | 26 | 19.49 | -86.96 | -67.47 | -79.11 | -9.84 | 1,634 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -43.50 | -33.55 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 3.16 | -31.06 | -27.90 |
| Taylor Swift pregnant by June 30, 2027? | 6.95 | -32.41 | -25.46 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.48 | -32.00 | -24.52 |
| Will Canada's monthly inflation be -0.4% or higher in December? | 5.69 | -29.33 | -23.64 |
| Will "007 First Light" win Outstanding Story-Rich Game at the 2026 Steam Awards? | 1.29 | -24.36 | -23.07 |
| Democratic 2028 presidential odds 66-68% on December 25? | 0.35 | -22.27 | -21.92 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.65 | -18.50 | -16.85 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 3.89 | 12.59 | 16.48 |
| Teyonah Parris as Monica Rambeau? | 14.40 | 2.09 | 16.49 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.94 | 8.66 | 16.59 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 4.01 | 14.70 | 18.71 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 17.23 | 2.64 | 19.87 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 10.35 | 14.31 | 24.66 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 5.93 | 26.20 | 32.13 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |