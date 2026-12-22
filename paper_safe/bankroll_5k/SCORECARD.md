# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 97 (83.8 h of data).
- **Reward:** $932.31 (pessimistic $416.78, optimistic $1,373.06).
- **Fill PnL** (marked to mid): $-539.26 on 1,223 fills, $21,682 traded.
- **Net:** $393.05, pessimistic $-122.48. That is about $113 per day (pessimistic $-35).
- **Hours with a positive net:** 56 of 97.

- **Open inventory now:** $4,261.90 across 103 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $197.26, pessimistic $-318.27. Inventory at liquidation $4,066.11 against $4,261.90 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +7.86% (pessimistic -2.45%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 35 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $106.05 (pessimistic $43.24, optimistic $168.45).
- **Fill PnL** (marked to mid): $-56.03 on 197 fills, $3,936 traded.
- **Net:** $50.03, pessimistic $-12.79. That is about $57 per day (pessimistic $-15).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261221/09 | 30 | 5 | 7.47 | -13.72 | -6.25 | -10.25 | -1.48 | 4,424 |
| 20261221/10 | 26 | 0 | 0.52 | 0.37 | 0.90 | 0.59 | +nan | 4,424 |
| 20261221/10 | 34 | 17 | 5.05 | 51.70 | 56.76 | 53.89 | -1.33 | 4,486 |
| 20261221/11 | 32 | 2 | 2.97 | -13.59 | -10.62 | -12.33 | +0.10 | 4,423 |
| 20261221/12 | 34 | 3 | 5.63 | 3.09 | 8.72 | 5.42 | -0.83 | 4,230 |
| 20261221/13 | 30 | 10 | 4.71 | -14.08 | -9.37 | -12.11 | -3.64 | 4,254 |
| 20261221/14 | 31 | 4 | 4.77 | -14.80 | -10.03 | -12.93 | -2.97 | 4,157 |
| 20261221/15 | 33 | 6 | 3.00 | -21.11 | -18.10 | -19.85 | -11.83 | 4,102 |
| 20261221/15 | 30 | 6 | 2.28 | -2.24 | 0.04 | -1.36 | -3.08 | 4,085 |
| 20261221/16 | 36 | 17 | 5.28 | 2.04 | 7.32 | 4.11 | -3.31 | 4,145 |
| 20261221/17 | 41 | 9 | 6.01 | -7.78 | -1.77 | -5.23 | -11.63 | 4,194 |
| 20261221/18 | 40 | 1 | 4.28 | 19.53 | 23.81 | 21.25 | +1.50 | 4,117 |
| 20261221/19 | 39 | 10 | 4.48 | 6.86 | 11.34 | 8.79 | -0.26 | 4,104 |
| 20261221/20 | 33 | 10 | 6.31 | -9.36 | -3.04 | -6.90 | -1.05 | 4,099 |
| 20261221/23 | 41 | 3 | 4.49 | 25.99 | 30.49 | 27.68 | -0.76 | 4,135 |
| 20261222/00 | 37 | 5 | 4.79 | -13.08 | -8.29 | -11.27 | +0.22 | 4,189 |
| 20261222/01 | 40 | 5 | 4.32 | -9.21 | -4.88 | -7.44 | -2.41 | 4,261 |
| 20261222/02 | 39 | 12 | 4.71 | -18.35 | -13.64 | -16.30 | -1.74 | 4,368 |
| 20261222/03 | 37 | 6 | 5.83 | -2.33 | 3.50 | 0.26 | +0.91 | 4,265 |
| 20261222/04 | 40 | 0 | 3.14 | -5.15 | -2.02 | -3.76 | +nan | 4,259 |
| 20261222/04 | 33 | 4 | 1.95 | 21.81 | 23.76 | 22.57 | -0.46 | 4,231 |
| 20261222/05 | 34 | 32 | 5.62 | -12.80 | -7.18 | -10.43 | -4.76 | 4,363 |
| 20261222/06 | 35 | 16 | 4.06 | 25.52 | 29.58 | 27.18 | -0.65 | 4,394 |
| 20261222/07 | 39 | 12 | 5.25 | -16.46 | -11.21 | -14.42 | -1.69 | 4,366 |
| 20261222/08 | 40 | 6 | 5.58 | -12.80 | -7.22 | -10.53 | -2.52 | 4,305 |
| 20261222/09 | 39 | 6 | 4.37 | 1.52 | 5.89 | 3.19 | +0.81 | 4,347 |
| 20261222/10 | 30 | 0 | 0.71 | 0.17 | 0.88 | 0.44 | +nan | 4,347 |
| 20261222/10 | 33 | 9 | 5.09 | 0.32 | 5.41 | 2.37 | -0.53 | 4,313 |
| 20261222/11 | 34 | 8 | 3.81 | -4.18 | -0.37 | -2.60 | -1.23 | 4,249 |
| 20261222/12 | 35 | 10 | 5.92 | -10.14 | -4.23 | -7.61 | +0.68 | 4,262 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -45.38 | -35.43 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 4.26 | -32.61 | -28.34 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.48 | -32.00 | -24.52 |
| Will Canada's monthly inflation be -0.4% or higher in December? | 5.69 | -29.33 | -23.64 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.65 | -22.51 | -17.86 |
| Will the average Ornn H100 rental price in February 2027 be above $2.60? | 11.09 | -27.92 | -16.82 |
| Will "Slay the Spire 2" win Best Handheld Game at the 2026 Steam Awards? | 8.04 | -24.06 | -16.02 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 4.01 | 14.70 | 18.71 |
| Will "The Hunger Games: Sunrise on the Reaping" gross at least $5M on its 5th we | 17.23 | 2.64 | 19.87 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.7%? | 19.64 | 4.16 | 23.81 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 10.35 | 14.31 | 24.66 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 5.93 | 26.20 | 32.13 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 12.32 | 71.08 | 83.40 |