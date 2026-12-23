# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_min_safe`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $2,500, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 60 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $373.11 (pessimistic $147.34, optimistic $559.46).
- **Fill PnL** (marked to mid): $-514.57 on 1,059 fills, $8,515 traded.
- **Net:** $-141.46, pessimistic $-367.23. That is about $-75 per day (pessimistic $-195).
- **Hours with a positive net:** 24 of 45.

- **Open inventory now:** $1,600.24 across 136 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-231.82, pessimistic $-457.59. Inventory at liquidation $1,509.88 against $1,600.24 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = -2.83% (pessimistic -7.34%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 227 markets with about $5,650 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $205.69 (pessimistic $81.93, optimistic $313.02).
- **Fill PnL** (marked to mid): $-317.50 on 582 fills, $4,617 traded.
- **Net:** $-111.81, pessimistic $-235.56. That is about $-111 per day (pessimistic $-234).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 206 | 21 | 7.23 | -14.50 | -7.27 | -11.57 | -2.17 | 160 |
| 20261221/17 | 204 | 27 | 9.69 | -10.99 | -1.29 | -7.89 | -3.40 | 254 |
| 20261221/18 | 212 | 16 | 7.45 | -7.86 | -0.41 | -4.99 | -2.48 | 329 |
| 20261221/19 | 214 | 34 | 7.14 | -54.74 | -47.60 | -51.86 | -3.30 | 462 |
| 20261221/20 | 204 | 58 | 7.94 | 23.44 | 31.38 | 26.65 | -1.48 | 622 |
| 20261221/23 | 194 | 22 | 4.79 | -18.00 | -13.21 | -16.08 | -3.35 | 752 |
| 20261222/00 | 198 | 10 | 6.97 | 3.28 | 10.26 | 6.07 | -1.43 | 840 |
| 20261222/01 | 198 | 8 | 7.55 | -6.45 | 1.10 | -3.32 | +0.42 | 871 |
| 20261222/02 | 200 | 7 | 6.62 | 0.45 | 7.07 | 3.21 | +1.34 | 878 |
| 20261222/03 | 183 | 20 | 7.47 | -7.29 | 0.18 | -4.10 | -2.60 | 849 |
| 20261222/04 | 201 | 16 | 7.17 | -6.19 | 0.98 | -3.35 | -1.98 | 903 |
| 20261222/05 | 213 | 25 | 8.01 | -7.63 | 0.38 | -4.68 | -1.57 | 901 |
| 20261222/06 | 197 | 27 | 11.95 | -8.85 | 3.10 | -4.49 | -2.51 | 914 |
| 20261222/07 | 201 | 18 | 7.29 | -14.77 | -7.48 | -12.09 | -1.92 | 931 |
| 20261222/08 | 197 | 15 | 7.47 | -1.90 | 5.57 | 0.80 | -3.07 | 1,065 |
| 20261222/09 | 201 | 19 | 8.14 | -2.72 | 5.42 | 0.30 | -2.14 | 1,158 |
| 20261222/10 | 195 | 28 | 7.24 | -3.45 | 3.79 | -0.62 | -1.88 | 1,201 |
| 20261222/11 | 196 | 23 | 7.88 | -19.43 | -11.55 | -16.12 | -1.62 | 1,214 |
| 20261222/12 | 198 | 19 | 10.49 | -14.33 | -3.84 | -10.16 | -2.17 | 1,219 |
| 20261222/13 | 201 | 25 | 9.30 | -14.44 | -5.14 | -10.55 | -1.60 | 1,272 |
| 20261222/14 | 197 | 39 | 9.63 | -10.72 | -1.09 | -6.81 | -3.32 | 1,342 |
| 20261222/15 | 197 | 32 | 7.04 | -3.60 | 3.44 | -0.67 | -2.67 | 1,347 |
| 20261222/16 | 215 | 27 | 11.00 | -10.49 | 0.51 | -6.10 | -2.65 | 1,391 |
| 20261222/17 | 215 | 14 | 12.11 | 16.15 | 28.26 | 21.08 | -0.81 | 1,477 |
| 20261222/18 | 204 | 19 | 8.26 | -15.44 | -7.18 | -12.03 | -2.84 | 1,392 |
| 20261222/19 | 212 | 20 | 8.45 | -19.86 | -11.41 | -16.42 | -1.45 | 1,420 |
| 20261222/20 | 202 | 15 | 8.43 | -41.33 | -32.90 | -38.13 | -1.89 | 1,238 |
| 20261222/21 | 214 | 22 | 7.01 | -8.23 | -1.21 | -5.54 | -2.68 | 1,238 |
| 20261222/22 | 225 | 25 | 7.02 | -19.91 | -12.88 | -17.23 | -3.87 | 1,296 |
| 20261222/23 | 228 | 31 | 8.94 | -0.59 | 8.35 | 2.80 | -1.39 | 1,447 |
| 20261223/00 | 206 | 23 | 8.29 | -53.77 | -45.48 | -50.44 | -0.44 | 1,388 |
| 20261223/01 | 213 | 18 | 8.31 | -6.56 | 1.75 | -3.42 | -1.23 | 1,358 |
| 20261223/02 | 222 | 36 | 6.17 | -23.60 | -17.43 | -21.19 | -2.30 | 1,411 |
| 20261223/03 | 229 | 8 | 5.15 | -7.27 | -2.12 | -5.30 | -1.38 | 1,402 |
| 20261223/04 | 228 | 13 | 7.96 | -4.93 | 3.03 | -1.98 | -3.17 | 1,425 |
| 20261223/05 | 219 | 8 | 5.20 | 10.62 | 15.82 | 12.71 | -1.48 | 1,470 |
| 20261223/06 | 203 | 19 | 9.32 | -64.78 | -55.45 | -60.94 | -3.62 | 1,430 |
| 20261223/07 | 211 | 25 | 9.50 | -3.45 | 6.05 | 0.43 | -3.47 | 1,416 |
| 20261223/08 | 217 | 27 | 8.60 | -18.17 | -9.57 | -14.59 | -1.40 | 1,368 |
| 20261223/09 | 222 | 43 | 8.68 | -5.10 | 3.58 | -1.62 | -1.78 | 1,440 |
| 20261223/10 | 227 | 21 | 9.29 | -0.29 | 9.00 | 3.53 | -3.07 | 1,549 |
| 20261223/11 | 233 | 39 | 10.64 | 2.51 | 13.15 | 6.39 | -1.42 | 1,612 |
| 20261223/12 | 224 | 46 | 11.18 | -45.62 | -34.43 | -40.82 | -2.37 | 1,670 |
| 20261223/13 | 224 | 26 | 10.63 | -9.22 | 1.41 | -5.00 | -0.61 | 1,569 |
| 20261223/14 | 227 | 25 | 8.50 | 15.43 | 23.93 | 18.91 | -0.33 | 1,600 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will there be at least 10500 measles cases in the U.S. in 2026? | 0.49 | -23.00 | -22.51 |
| Will OpenAI be the best AI lab on the Vals RSI Index at the end of December 2026 | 0.09 | -22.17 | -22.08 |
| NATO downs another Russian drone by December 31? | 2.71 | -21.47 | -18.76 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 0.14 | -15.30 | -15.15 |
| Will it rain in San Antonio, TX on December 23? | 0.61 | -14.78 | -14.17 |
| Will the average Ornn H200 rental price in March 2027 be above $5.00? | 1.05 | -10.32 | -9.26 |
| Will Artemis III launch by December 31, 2027? | 2.60 | -11.60 | -9.00 |
| Will Trump's approval rating be between 37.0 and 37.4 on December 25, 2026? | 1.68 | -9.50 | -7.82 |
| Will Ellie Cohanim be the next nominee for US Ambassador to the UN? | 0.63 | 5.76 | 6.39 |
| Will 22+ ships transit the Strait of Hormuz week of December 21? | 2.68 | 3.88 | 6.56 |
| Will Elon Musk’s net worth be between $900B and $1.00T on December 31, 2026? | 1.98 | 5.64 | 7.62 |
| Pedro Sánchez out as PM of Spain by January 15, 2027? | 0.47 | 7.54 | 8.00 |
| Will Export-control chip security become law this year? | 1.74 | 8.22 | 9.96 |
| Will Anthropic have the best Code Arena | WebDev AI at the end of December 2026? | 0.71 | 10.34 | 11.05 |
| Will Google be the second-best AI Agent Lab at the end of December 2026? | 1.03 | 12.66 | 13.69 |
| Will OpenAI have the best AI model on LiveBench (Coding) at the end of December  | 1.08 | 14.57 | 15.65 |