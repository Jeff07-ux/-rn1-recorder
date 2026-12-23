# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_min_safe`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $500, 2 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 60 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $72.86 (pessimistic $29.79, optimistic $111.02).
- **Fill PnL** (marked to mid): $-125.83 on 251 fills, $1,925 traded.
- **Net:** $-52.97, pessimistic $-96.05. That is about $-28 per day (pessimistic $-51).
- **Hours with a positive net:** 24 of 45.

- **Open inventory now:** $449.34 across 30 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-71.40, pessimistic $-114.48. Inventory at liquidation $430.91 against $449.34 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -5.30% (pessimistic -9.60%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 49 markets with about $1,130 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $41.49 (pessimistic $16.86, optimistic $64.53).
- **Fill PnL** (marked to mid): $-90.32 on 142 fills, $1,122 traded.
- **Net:** $-48.82, pessimistic $-73.46. That is about $-49 per day (pessimistic $-73).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 44 | 0 | 1.39 | 0.00 | 1.39 | 0.56 | +nan | 0 |
| 20261221/17 | 42 | 4 | 1.05 | 0.30 | 1.35 | 0.73 | -3.50 | 30 |
| 20261221/18 | 46 | 3 | 1.11 | -0.42 | 0.69 | -0.01 | -2.48 | 39 |
| 20261221/19 | 47 | 4 | 1.37 | -4.57 | -3.20 | -3.99 | -5.10 | 51 |
| 20261221/20 | 46 | 20 | 1.44 | 4.00 | 5.44 | 4.55 | -1.49 | 84 |
| 20261221/23 | 47 | 5 | 0.66 | -0.96 | -0.31 | -0.72 | -5.99 | 101 |
| 20261222/00 | 47 | 1 | 1.26 | 0.11 | 1.37 | 0.64 | -1.50 | 103 |
| 20261222/01 | 45 | 2 | 1.48 | -2.23 | -0.76 | -1.69 | +1.50 | 119 |
| 20261222/02 | 47 | 1 | 1.61 | 2.57 | 4.18 | 3.21 | +4.25 | 129 |
| 20261222/03 | 47 | 7 | 1.84 | -4.26 | -2.42 | -3.47 | -1.85 | 155 |
| 20261222/04 | 49 | 8 | 1.21 | -1.85 | -0.64 | -1.31 | +0.61 | 180 |
| 20261222/05 | 54 | 8 | 1.51 | -2.20 | -0.69 | -1.56 | -2.70 | 213 |
| 20261222/06 | 53 | 3 | 2.95 | -0.59 | 2.36 | 0.92 | -2.48 | 224 |
| 20261222/07 | 56 | 4 | 1.28 | -9.02 | -7.74 | -8.55 | -3.12 | 255 |
| 20261222/08 | 52 | 0 | 0.90 | 0.45 | 1.35 | 0.76 | +nan | 255 |
| 20261222/09 | 54 | 6 | 1.45 | -6.63 | -5.18 | -6.12 | -2.93 | 297 |
| 20261222/10 | 54 | 3 | 1.06 | 2.37 | 3.43 | 2.76 | -1.61 | 320 |
| 20261222/11 | 49 | 4 | 1.51 | -15.46 | -13.95 | -14.82 | -6.33 | 282 |
| 20261222/12 | 46 | 6 | 2.01 | -6.68 | -4.67 | -5.93 | -3.37 | 264 |
| 20261222/13 | 49 | 5 | 2.26 | 11.01 | 13.27 | 12.04 | -2.21 | 257 |
| 20261222/14 | 51 | 15 | 2.03 | -1.44 | 0.58 | -0.58 | -1.23 | 275 |
| 20261222/15 | 54 | 10 | 1.50 | -0.15 | 1.35 | 0.51 | -0.60 | 317 |
| 20261222/16 | 54 | 2 | 2.29 | -12.82 | -10.53 | -11.90 | -6.58 | 310 |
| 20261222/17 | 49 | 7 | 2.29 | 3.74 | 6.03 | 4.65 | +0.72 | 343 |
| 20261222/18 | 50 | 7 | 2.00 | -13.89 | -11.89 | -13.10 | -3.56 | 331 |
| 20261222/19 | 50 | 8 | 2.17 | -13.96 | -11.80 | -12.87 | -0.54 | 361 |
| 20261222/20 | 46 | 2 | 1.89 | -9.65 | -7.77 | -8.91 | -3.50 | 285 |
| 20261222/21 | 48 | 5 | 1.45 | 5.54 | 6.99 | 6.10 | -1.09 | 281 |
| 20261222/22 | 48 | 4 | 1.38 | 0.19 | 1.57 | 0.70 | -0.25 | 296 |
| 20261222/23 | 50 | 7 | 1.69 | -1.83 | -0.13 | -1.21 | -0.84 | 336 |
| 20261223/00 | 49 | 0 | 1.68 | -14.87 | -13.18 | -14.10 | +nan | 321 |
| 20261223/01 | 54 | 5 | 1.80 | -1.77 | 0.03 | -1.15 | -1.65 | 311 |
| 20261223/02 | 52 | 13 | 1.14 | -22.11 | -20.97 | -21.69 | -3.76 | 342 |
| 20261223/03 | 52 | 0 | 0.81 | -5.89 | -5.07 | -5.57 | +nan | 336 |
| 20261223/04 | 48 | 6 | 1.12 | 8.75 | 9.87 | 9.17 | -2.50 | 323 |
| 20261223/05 | 53 | 4 | 1.37 | -6.47 | -5.11 | -5.96 | -5.67 | 332 |
| 20261223/06 | 54 | 3 | 1.81 | -0.42 | 1.39 | 0.28 | -2.50 | 331 |
| 20261223/07 | 52 | 5 | 2.57 | 7.90 | 10.46 | 8.95 | -7.95 | 319 |
| 20261223/08 | 51 | 8 | 1.71 | -17.35 | -15.64 | -16.65 | -0.80 | 351 |
| 20261223/09 | 52 | 4 | 2.45 | -0.33 | 2.12 | 0.93 | -3.00 | 371 |
| 20261223/10 | 50 | 13 | 1.73 | 1.44 | 3.16 | 2.13 | -4.48 | 436 |
| 20261223/11 | 50 | 5 | 1.59 | 2.36 | 3.95 | 2.99 | -2.97 | 436 |
| 20261223/12 | 47 | 9 | 1.74 | 6.47 | 8.22 | 7.16 | -2.68 | 436 |
| 20261223/13 | 48 | 5 | 1.86 | -9.98 | -8.13 | -9.26 | -2.67 | 413 |
| 20261223/14 | 49 | 10 | 1.45 | 4.78 | 6.24 | 5.36 | +0.90 | 449 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| NATO downs another Russian drone by December 31? | 1.42 | -12.95 | -11.53 |
| Israel military action against Lebanon on December 23? | 0.44 | -9.24 | -8.80 |
| Will it rain in Dallas, TX on December 22? | 0.40 | -7.91 | -7.51 |
| Will Trump's approval rating be between 37.0 and 37.4 on December 25, 2026? | 0.60 | -6.70 | -6.10 |
| Will Artemis III launch by December 31, 2027? | 1.47 | -7.55 | -6.08 |
| Will open-weight models take between 60% and 65% of OpenRouter tokens the week o | 0.27 | -5.60 | -5.33 |
| Will OpenAI have the best AI model on LiveBench (Coding) at the end of December  | 0.27 | -4.10 | -3.83 |
| Will Argentina's monthly inflation in December 2026 be between 1.7% and 1.9%? | 0.39 | -4.00 | -3.61 |
| Russia x Ukraine major prisoner exchange by December 31, 2026? | 0.55 | 1.61 | 2.17 |
| O/U 5.5 Rounds | 2.11 | 0.31 | 2.42 |
| Will any AI model reach a Chatbot Arena score of at least 1550 by December 31? | 0.96 | 1.47 | 2.43 |
| Will Viper's Worlds 2026 skin be Ezreal? | 0.20 | 2.90 | 3.10 |
| Will Xiaomi have the best Chinese AI model at the end of December 2026? | 0.91 | 2.20 | 3.11 |
| Will it rain in Tampa, FL on December 22? | 0.09 | 3.60 | 3.69 |
| Will Ellie Cohanim be the next nominee for US Ambassador to the UN? | 0.26 | 4.00 | 4.26 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 5.12 | 2.75 | 7.87 |