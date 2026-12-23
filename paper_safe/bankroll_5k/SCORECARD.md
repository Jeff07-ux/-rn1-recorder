# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261218/20.

## Since start
- **Hours replayed:** 127 (108.8 h of data).
- **Reward:** $1,127.75 (pessimistic $499.80, optimistic $1,669.64).
- **Fill PnL** (marked to mid): $-727.45 on 1,570 fills, $27,744 traded.
- **Net:** $400.31, pessimistic $-227.64. That is about $88 per day (pessimistic $-50).
- **Hours with a positive net:** 72 of 127.

- **Open inventory now:** $4,217.47 across 116 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $176.73, pessimistic $-451.22. Inventory at liquidation $3,993.89 against $4,217.47 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +8.01% (pessimistic -4.55%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 38 markets with about $4,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $145.79 (pessimistic $60.58, optimistic $220.56).
- **Fill PnL** (marked to mid): $-198.58 on 228 fills, $4,005 traded.
- **Net:** $-52.78, pessimistic $-138.00. That is about $-63 per day (pessimistic $-166).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261222/13 | 33 | 13 | 7.02 | -0.14 | 6.88 | 3.29 | -0.20 | 4,272 |
| 20261222/14 | 36 | 24 | 8.48 | 21.48 | 29.96 | 25.05 | -0.47 | 4,023 |
| 20261222/15 | 32 | 12 | 5.97 | 7.45 | 13.42 | 10.27 | -1.02 | 4,068 |
| 20261222/15 | 36 | 16 | 3.71 | 1.96 | 5.67 | 3.44 | -3.23 | 4,080 |
| 20261222/16 | 39 | 23 | 9.92 | 8.57 | 18.49 | 12.83 | -0.55 | 3,923 |
| 20261222/17 | 38 | 31 | 14.56 | -28.94 | -14.38 | -22.05 | -1.03 | 4,014 |
| 20261222/18 | 42 | 11 | 11.25 | -37.64 | -26.39 | -32.89 | -1.45 | 4,011 |
| 20261222/19 | 39 | 23 | 10.89 | -17.60 | -6.70 | -12.94 | -2.01 | 3,935 |
| 20261222/20 | 36 | 10 | 7.71 | -0.46 | 7.25 | 2.64 | +0.44 | 3,939 |
| 20261222/20 | 31 | 1 | 0.11 | -0.06 | 0.05 | -0.02 | +1.25 | 3,947 |
| 20261222/21 | 34 | 10 | 6.23 | 1.94 | 8.18 | 4.52 | -0.40 | 4,115 |
| 20261222/22 | 37 | 7 | 5.06 | 0.44 | 5.50 | 2.57 | -2.51 | 4,160 |
| 20261222/23 | 38 | 23 | 5.43 | -6.37 | -0.94 | -4.01 | -1.14 | 4,033 |
| 20261223/00 | 42 | 11 | 5.06 | 4.87 | 9.94 | 7.10 | +0.16 | 4,024 |
| 20261223/01 | 42 | 6 | 6.66 | -9.96 | -3.30 | -7.42 | -1.73 | 4,025 |
| 20261223/02 | 40 | 3 | 4.03 | 10.40 | 14.43 | 12.02 | -2.43 | 4,035 |
| 20261223/03 | 33 | 0 | 2.71 | -8.15 | -5.44 | -6.96 | +nan | 4,027 |
| 20261223/04 | 46 | 8 | 7.74 | 24.09 | 31.83 | 27.35 | -1.88 | 4,103 |
| 20261223/05 | 36 | 17 | 7.89 | -55.62 | -47.73 | -52.43 | -2.99 | 4,244 |
| 20261223/06 | 40 | 16 | 8.66 | -4.90 | 3.76 | -1.46 | -1.72 | 4,156 |
| 20261223/07 | 42 | 11 | 6.46 | -7.75 | -1.29 | -5.08 | -1.93 | 4,110 |
| 20261223/08 | 42 | 11 | 6.33 | 8.12 | 14.45 | 10.79 | -3.88 | 4,189 |
| 20261223/09 | 32 | 4 | 0.98 | -5.30 | -4.32 | -4.91 | -1.05 | 4,235 |
| 20261223/09 | 38 | 1 | 4.79 | -22.50 | -17.71 | -20.59 | -0.50 | 4,259 |
| 20261223/10 | 42 | 11 | 6.09 | -23.04 | -16.94 | -20.51 | -3.59 | 4,241 |
| 20261223/11 | 41 | 6 | 8.48 | -13.96 | -5.47 | -9.98 | -1.58 | 4,258 |
| 20261223/12 | 35 | 11 | 8.86 | 34.02 | 42.88 | 37.53 | -2.42 | 4,250 |
| 20261223/13 | 44 | 11 | 6.19 | -41.31 | -35.11 | -38.86 | -7.03 | 4,359 |
| 20261223/14 | 36 | 7 | 4.83 | -4.27 | 0.55 | -2.31 | -0.98 | 4,297 |
| 20261223/14 | 38 | 9 | 3.33 | -23.58 | -20.26 | -22.15 | -0.12 | 4,217 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 9.95 | -45.76 | -35.81 |
| Taylor Swift pregnant by June 30, 2027? | 7.48 | -37.30 | -29.82 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 4.66 | -33.99 | -29.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.48 | -32.00 | -24.52 |
| Will Canada's monthly inflation be -0.4% or higher in December? | 5.69 | -29.33 | -23.64 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 5.99 | -26.80 | -20.81 |
| Will the median home value in the US be less than $403,000 on December 31? | 13.22 | -30.52 | -17.30 |
| Will the average Ornn H100 rental price in February 2027 be above $2.60? | 11.09 | -27.92 | -16.82 |
| Will "007 First Light" win Outstanding Story-Rich Game at the 2026 Steam Awards? | 6.78 | 14.28 | 21.06 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 19.29 | 9.36 | 28.64 |
| Will the U.K.’s September 2026–November 2026 unemployment rate be 4.7%? | 23.17 | 7.67 | 30.84 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 5.93 | 26.20 | 32.13 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 13.40 | 20.08 | 33.48 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 19.75 | 14.66 | 34.42 |
| Will JD Vance say "Charlie" or "Kirk" 10+ times during his AmericaFest 2026 spee | 14.94 | 21.19 | 36.13 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 1.07 | 49.36 | 50.44 |