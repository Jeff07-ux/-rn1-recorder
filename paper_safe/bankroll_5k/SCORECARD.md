# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 48 (41.5 h of data).
- **Reward:** $649.14 (pessimistic $295.17, optimistic $940.29).
- **Fill PnL** (marked to mid): $-401.86 on 755 fills, $13,256 traded.
- **Net:** $247.28, pessimistic $-106.69. That is about $143 per day (pessimistic $-62).
- **Hours with a positive net:** 29 of 48.

- **Open inventory now:** $3,710.67 across 80 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $74.82, pessimistic $-279.15. Inventory at liquidation $3,538.21 against $3,710.67 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +4.95% (pessimistic -2.13%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 34 markets with about $3,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $251.55 (pessimistic $111.58, optimistic $371.15).
- **Fill PnL** (marked to mid): $-70.09 on 267 fills, $4,835 traded.
- **Net:** $181.46, pessimistic $41.49. That is about $207 per day (pessimistic $47).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261218/20 | 49 | 28 | 23.46 | 8.81 | 32.27 | 20.54 | -2.64 | 250 |
| 20261218/21 | 46 | 27 | 23.04 | -6.36 | 16.68 | 5.68 | -0.29 | 472 |
| 20261218/22 | 46 | 32 | 19.32 | 5.91 | 25.22 | 14.72 | -0.96 | 642 |
| 20261218/23 | 45 | 40 | 22.39 | 7.73 | 30.12 | 17.96 | -1.32 | 727 |
| 20261218/23 | 40 | 3 | 2.26 | -11.90 | -9.63 | -10.76 | -2.99 | 700 |
| 20261219/00 | 41 | 17 | 22.59 | 14.36 | 36.96 | 27.02 | -1.22 | 632 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -43.69 | -33.73 |
| Taylor Swift pregnant by June 30, 2027? | 6.87 | -32.41 | -25.54 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 2.92 | -27.75 | -24.83 |
| Will Canada's monthly inflation be -0.4% or higher in December? | 5.69 | -29.33 | -23.64 |
| Will "007 First Light" win Outstanding Story-Rich Game at the 2026 Steam Awards? | 1.29 | -24.36 | -23.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.72 | -16.00 | -15.28 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.49 | -15.50 | -14.01 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.14 | -20.50 | -13.36 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.7%? | 12.41 | 1.50 | 13.91 |
| Teyonah Parris as Monica Rambeau? | 14.40 | 2.09 | 16.49 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 4.01 | 14.70 | 18.71 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 17.23 | 2.64 | 19.87 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 10.35 | 14.31 | 24.66 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 5.93 | 26.20 | 32.13 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 7.64 | 27.54 | 35.18 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |