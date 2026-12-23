# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_min_safe`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 60 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $149.62 (pessimistic $59.62, optimistic $217.43).
- **Fill PnL** (marked to mid): $-158.08 on 335 fills, $2,633 traded.
- **Net:** $-8.46, pessimistic $-98.46. That is about $-4 per day (pessimistic $-52).
- **Hours with a positive net:** 22 of 45.

- **Open inventory now:** $328.02 across 29 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-22.36, pessimistic $-112.36. Inventory at liquidation $314.12 against $328.02 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.85% (pessimistic -9.85%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 53 markets with about $1,210 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $80.46 (pessimistic $31.79, optimistic $121.17).
- **Fill PnL** (marked to mid): $-105.41 on 180 fills, $1,492 traded.
- **Net:** $-24.96, pessimistic $-73.62. That is about $-25 per day (pessimistic $-73).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 44 | 1 | 2.90 | -0.90 | 2.00 | 0.28 | -5.50 | 10 |
| 20261221/17 | 43 | 6 | 4.66 | -0.79 | 3.86 | 0.43 | -4.63 | 28 |
| 20261221/18 | 47 | 7 | 2.82 | -1.26 | 1.55 | -0.11 | -2.10 | 43 |
| 20261221/19 | 48 | 6 | 2.71 | -6.48 | -3.77 | -5.37 | -6.14 | 70 |
| 20261221/20 | 46 | 26 | 3.02 | 2.44 | 5.45 | 3.73 | -1.87 | 132 |
| 20261221/23 | 49 | 10 | 1.56 | -5.94 | -4.38 | -5.32 | -4.15 | 145 |
| 20261222/00 | 47 | 4 | 2.91 | 1.77 | 4.68 | 2.95 | -0.58 | 158 |
| 20261222/01 | 46 | 2 | 3.09 | -5.64 | -2.55 | -4.27 | +0.50 | 170 |
| 20261222/02 | 47 | 1 | 3.27 | 1.06 | 4.34 | 2.43 | +3.25 | 163 |
| 20261222/03 | 48 | 7 | 3.57 | -5.08 | -1.52 | -3.47 | -2.63 | 162 |
| 20261222/04 | 51 | 7 | 3.44 | -4.73 | -1.29 | -3.32 | -0.75 | 257 |
| 20261222/05 | 51 | 13 | 3.03 | 4.04 | 7.07 | 5.19 | -1.28 | 284 |
| 20261222/06 | 51 | 7 | 5.27 | 1.49 | 6.76 | 4.07 | -0.60 | 285 |
| 20261222/07 | 54 | 5 | 3.23 | -9.22 | -5.99 | -8.04 | -2.50 | 287 |
| 20261222/08 | 55 | 3 | 2.72 | -3.61 | -0.88 | -2.77 | -3.85 | 295 |
| 20261222/09 | 54 | 8 | 3.25 | -1.36 | 1.88 | -0.19 | -3.24 | 367 |
| 20261222/10 | 50 | 7 | 2.48 | 1.99 | 4.47 | 2.94 | -2.42 | 363 |
| 20261222/11 | 49 | 5 | 2.96 | -16.10 | -13.14 | -14.73 | -1.21 | 345 |
| 20261222/12 | 47 | 9 | 4.48 | -9.84 | -5.36 | -8.08 | -2.94 | 356 |
| 20261222/13 | 49 | 8 | 4.24 | 8.67 | 12.91 | 10.50 | -1.89 | 413 |
| 20261222/14 | 47 | 13 | 3.57 | -3.17 | 0.40 | -1.69 | -4.01 | 428 |
| 20261222/15 | 47 | 9 | 2.76 | 5.69 | 8.45 | 6.92 | -1.87 | 426 |
| 20261222/16 | 47 | 5 | 3.22 | -4.70 | -1.49 | -3.45 | -5.95 | 376 |
| 20261222/17 | 48 | 6 | 4.15 | -1.56 | 2.59 | 0.15 | -0.63 | 403 |
| 20261222/18 | 47 | 11 | 4.16 | -12.97 | -8.81 | -11.25 | -3.75 | 323 |
| 20261222/19 | 48 | 4 | 3.71 | -4.09 | -0.38 | -2.51 | -4.31 | 320 |
| 20261222/20 | 47 | 5 | 3.58 | -9.15 | -5.58 | -7.71 | -2.88 | 255 |
| 20261222/21 | 48 | 8 | 2.57 | -1.42 | 1.16 | -0.41 | -2.02 | 231 |
| 20261222/22 | 48 | 7 | 2.36 | -10.90 | -8.54 | -10.00 | -1.31 | 274 |
| 20261222/23 | 51 | 11 | 3.84 | -4.15 | -0.31 | -2.69 | -1.45 | 316 |
| 20261223/00 | 51 | 3 | 3.33 | -7.27 | -3.94 | -5.94 | +1.43 | 324 |
| 20261223/01 | 55 | 3 | 3.72 | -5.50 | -1.77 | -4.17 | -1.04 | 285 |
| 20261223/02 | 53 | 17 | 2.19 | 3.88 | 6.08 | 4.74 | -3.48 | 327 |
| 20261223/03 | 55 | 1 | 1.72 | -1.00 | 0.72 | -0.32 | -1.00 | 341 |
| 20261223/04 | 53 | 6 | 2.57 | 6.23 | 8.80 | 7.26 | -2.42 | 328 |
| 20261223/05 | 55 | 4 | 2.65 | -6.77 | -4.12 | -5.73 | -3.14 | 358 |
| 20261223/06 | 55 | 4 | 3.78 | -10.16 | -6.38 | -8.75 | -3.29 | 310 |
| 20261223/07 | 53 | 10 | 4.69 | -10.48 | -5.79 | -8.48 | -3.97 | 337 |
| 20261223/08 | 51 | 13 | 3.43 | -18.56 | -15.13 | -17.09 | -1.62 | 320 |
| 20261223/09 | 51 | 5 | 3.23 | -3.64 | -0.42 | -2.30 | -1.74 | 286 |
| 20261223/10 | 54 | 12 | 3.55 | -1.61 | 1.94 | -0.20 | -4.86 | 352 |
| 20261223/11 | 53 | 12 | 4.62 | 3.18 | 7.80 | 4.78 | -1.68 | 369 |
| 20261223/12 | 50 | 11 | 3.79 | -3.58 | 0.21 | -2.18 | -2.99 | 377 |
| 20261223/13 | 50 | 5 | 4.13 | -10.68 | -6.55 | -9.16 | -2.43 | 338 |
| 20261223/14 | 53 | 8 | 2.71 | 3.79 | 6.50 | 4.87 | -0.50 | 328 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| NATO downs another Russian drone by December 31? | 2.68 | -21.47 | -18.79 |
| Will Artemis III launch by December 31, 2027? | 2.13 | -10.60 | -8.47 |
| Israel military action against Lebanon on December 23? | 1.34 | -8.34 | -7.00 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 10.40 | -16.71 | -6.31 |
| Will it rain in Atlanta, GA on December 22? | 0.72 | -6.79 | -6.07 |
| Will open-weight models take between 60% and 65% of OpenRouter tokens the week o | 0.55 | -6.00 | -5.45 |
| Will Trump's approval rating be between 37.0 and 37.4 on December 25, 2026? | 1.60 | -6.20 | -4.60 |
| Will OpenAI have the best AI model on LiveBench (Coding) at the end of December  | 0.57 | -4.73 | -4.16 |
| Democratic 2028 presidential odds 68-70% on December 25? | 3.01 | -0.45 | 2.56 |
| Will Paul vs. Doumbe go the distance? | 2.85 | -0.12 | 2.73 |
| Will Xiaomi have the best Chinese AI model at the end of December 2026? | 1.62 | 1.19 | 2.82 |
| Will Viper's Worlds 2026 skin be Ezreal? | 0.29 | 2.70 | 2.99 |
| Will Ellie Cohanim be the next nominee for US Ambassador to the UN? | 0.50 | 4.24 | 4.74 |
| Will open-weight models take between 75% and 80% of OpenRouter tokens the week o | 0.80 | 6.59 | 7.39 |
| Will Export-control chip security become law this year? | 0.70 | 8.90 | 9.59 |
| Will Google be the second-best AI Agent Lab at the end of December 2026? | 0.92 | 9.34 | 10.27 |