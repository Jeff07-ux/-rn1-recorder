# Paper trading: rewards bot, bankroll $10,000 (forward test)

Strategy: `paper_rw_1back_jump_min_safe`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $5,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 60 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $486.52 (pessimistic $190.62, optimistic $739.92).
- **Fill PnL** (marked to mid): $-628.63 on 1,468 fills, $12,052 traded.
- **Net:** $-142.11, pessimistic $-438.01. That is about $-75 per day (pessimistic $-232).
- **Hours with a positive net:** 24 of 45.

- **Open inventory now:** $2,522.90 across 199 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-271.61, pessimistic $-567.51. Inventory at liquidation $2,393.40 against $2,522.90 at mid.
- **Bankroll:** $10,000, fixed (profits not reinvested). Net since start = -1.42% (pessimistic -4.38%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 381 markets with about $9,460 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $264.23 (pessimistic $104.35, optimistic $404.72).
- **Fill PnL** (marked to mid): $-373.19 on 788 fills, $6,335 traded.
- **Net:** $-108.96, pessimistic $-268.84. That is about $-108 per day (pessimistic $-267).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 416 | 32 | 10.33 | -14.34 | -4.01 | -10.31 | -1.79 | 264 |
| 20261221/17 | 406 | 32 | 12.39 | -9.68 | 2.71 | -5.54 | -3.31 | 396 |
| 20261221/18 | 415 | 25 | 9.96 | -13.61 | -3.65 | -9.78 | -3.19 | 541 |
| 20261221/19 | 410 | 41 | 9.97 | -64.55 | -54.58 | -60.68 | -2.73 | 640 |
| 20261221/20 | 399 | 67 | 10.50 | 18.63 | 29.13 | 22.80 | -1.61 | 862 |
| 20261221/23 | 385 | 27 | 7.19 | -19.13 | -11.93 | -16.30 | -2.98 | 1,011 |
| 20261222/00 | 383 | 18 | 10.33 | -8.59 | 1.74 | -4.31 | -1.40 | 1,119 |
| 20261222/01 | 369 | 15 | 10.64 | -7.78 | 2.86 | -3.56 | -0.45 | 1,174 |
| 20261222/02 | 371 | 13 | 8.83 | 10.55 | 19.38 | 14.13 | +0.98 | 1,222 |
| 20261222/03 | 362 | 26 | 10.03 | -8.65 | 1.38 | -4.49 | -3.10 | 1,227 |
| 20261222/04 | 377 | 25 | 9.62 | -10.77 | -1.15 | -7.01 | -1.70 | 1,351 |
| 20261222/05 | 378 | 40 | 10.64 | -12.55 | -1.90 | -8.58 | -1.31 | 1,366 |
| 20261222/06 | 355 | 34 | 15.01 | -9.64 | 5.37 | -4.32 | -1.84 | 1,482 |
| 20261222/07 | 362 | 26 | 9.47 | -18.46 | -8.98 | -14.90 | -2.24 | 1,453 |
| 20261222/08 | 355 | 34 | 9.90 | -22.70 | -12.80 | -19.07 | -1.67 | 1,619 |
| 20261222/09 | 364 | 28 | 10.24 | 1.33 | 11.57 | 5.15 | -1.86 | 1,759 |
| 20261222/10 | 357 | 45 | 9.66 | -12.08 | -2.41 | -8.40 | -1.85 | 1,861 |
| 20261222/11 | 356 | 28 | 11.27 | -24.98 | -13.71 | -20.11 | -2.38 | 1,985 |
| 20261222/12 | 348 | 32 | 12.60 | -12.01 | 0.59 | -7.03 | -1.58 | 2,057 |
| 20261222/13 | 354 | 42 | 11.34 | -12.91 | -1.57 | -8.27 | -1.38 | 2,185 |
| 20261222/14 | 353 | 50 | 12.35 | -3.53 | 8.82 | 1.41 | -3.01 | 2,283 |
| 20261222/15 | 352 | 46 | 9.31 | -8.70 | 0.61 | -4.90 | -2.40 | 2,228 |
| 20261222/16 | 366 | 34 | 14.30 | -11.95 | 2.34 | -6.31 | -2.15 | 2,150 |
| 20261222/17 | 372 | 18 | 15.14 | 17.95 | 33.09 | 24.02 | -1.05 | 2,263 |
| 20261222/18 | 366 | 20 | 9.94 | -8.91 | 1.03 | -4.87 | -2.60 | 2,158 |
| 20261222/19 | 379 | 33 | 10.79 | -20.67 | -9.88 | -16.33 | -1.50 | 2,259 |
| 20261222/20 | 372 | 25 | 11.01 | -48.01 | -37.01 | -43.79 | -2.70 | 1,935 |
| 20261222/21 | 387 | 31 | 9.09 | -13.37 | -4.28 | -9.89 | -3.38 | 1,919 |
| 20261222/22 | 388 | 35 | 9.27 | -25.50 | -16.23 | -21.95 | -2.76 | 2,034 |
| 20261222/23 | 388 | 40 | 10.99 | 2.47 | 13.46 | 6.63 | -1.26 | 2,116 |
| 20261223/00 | 383 | 29 | 11.04 | -54.11 | -43.06 | -49.56 | -1.14 | 2,064 |
| 20261223/01 | 377 | 21 | 10.85 | -10.61 | 0.24 | -6.55 | -1.08 | 2,010 |
| 20261223/02 | 380 | 48 | 8.37 | -26.32 | -17.94 | -23.15 | -1.91 | 2,134 |
| 20261223/03 | 394 | 18 | 7.03 | -4.65 | 2.39 | -1.97 | -1.31 | 2,184 |
| 20261223/04 | 395 | 22 | 10.73 | -7.56 | 3.17 | -3.65 | -1.90 | 2,221 |
| 20261223/05 | 359 | 15 | 6.92 | 1.33 | 8.25 | 4.05 | -1.12 | 2,291 |
| 20261223/06 | 355 | 28 | 11.28 | -74.44 | -63.16 | -69.90 | -3.46 | 2,135 |
| 20261223/07 | 369 | 29 | 11.37 | 4.39 | 15.76 | 8.97 | -3.05 | 2,109 |
| 20261223/08 | 371 | 26 | 11.85 | -22.52 | -10.66 | -17.64 | -1.42 | 2,117 |
| 20261223/09 | 368 | 53 | 10.71 | -6.41 | 4.30 | -2.10 | -2.07 | 2,268 |
| 20261223/10 | 385 | 35 | 12.12 | -0.36 | 11.76 | 4.57 | -2.47 | 2,437 |
| 20261223/11 | 389 | 50 | 13.92 | -2.31 | 11.61 | 2.82 | -1.24 | 2,508 |
| 20261223/12 | 380 | 64 | 13.19 | -45.81 | -32.62 | -40.18 | -2.23 | 2,614 |
| 20261223/13 | 376 | 38 | 13.79 | -21.60 | -7.81 | -16.17 | -1.34 | 2,505 |
| 20261223/14 | 381 | 30 | 11.22 | 14.46 | 25.68 | 19.01 | -0.75 | 2,523 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will there be at least 10500 measles cases in the U.S. in 2026? | 0.82 | -23.00 | -22.18 |
| Will OpenAI be the best AI lab on the Vals RSI Index at the end of December 2026 | 0.09 | -22.17 | -22.08 |
| NATO downs another Russian drone by December 31? | 2.71 | -21.47 | -18.76 |
| Will Mexico’s 2026 Annual Inflation be between 4.00% and 4.49%? | 0.40 | -15.30 | -14.90 |
| Will it rain in San Antonio, TX on December 23? | 0.62 | -14.78 | -14.16 |
| Will Thinking Machines Lab be acquired or acquihired before 2028? | 1.11 | -11.50 | -10.39 |
| Will the Central Bank of Colombia increase the monetary policy interest rate by  | 2.35 | -12.49 | -10.14 |
| Will the average Ornn H200 rental price in March 2027 be above $5.00? | 1.04 | -10.32 | -9.28 |
| Will Anthropic be the first company to have an AI model hit 1550 on Chatbot Aren | 0.90 | 6.14 | 7.03 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31, 2027? | 1.88 | 5.21 | 7.09 |
| Will OpenAI have the best AI model on LiveBench (Coding) at the end of December  | 1.12 | 6.17 | 7.29 |
| Will Elon Musk’s net worth be between $900B and $1.00T on December 31, 2026? | 1.98 | 5.64 | 7.62 |
| Will Export-control chip security become law this year? | 1.74 | 8.22 | 9.96 |
| Will Anthropic have the best Code Arena | WebDev AI at the end of December 2026? | 0.84 | 10.34 | 11.18 |
| Will Google be the second-best AI Agent Lab at the end of December 2026? | 1.12 | 12.66 | 13.78 |
| Will 6+ ships transit the Strait of Hormuz on any day week of December 14? | 0.93 | 15.87 | 16.79 |