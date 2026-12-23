# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_min_safe`. Size 5 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 60 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/16.

## Since start
- **Hours replayed:** 45 (45.2 h of data).
- **Reward:** $233.47 (pessimistic $93.74, optimistic $343.88).
- **Fill PnL** (marked to mid): $-293.97 on 605 fills, $4,611 traded.
- **Net:** $-60.49, pessimistic $-200.23. That is about $-32 per day (pessimistic $-106).
- **Hours with a positive net:** 23 of 45.

- **Open inventory now:** $696.50 across 61 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-94.22, pessimistic $-233.96. Inventory at liquidation $662.77 against $696.50 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = -3.02% (pessimistic -10.01%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 106 markets with about $2,420 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $130.59 (pessimistic $52.56, optimistic $197.61).
- **Fill PnL** (marked to mid): $-146.71 on 327 fills, $2,524 traded.
- **Net:** $-16.12, pessimistic $-94.15. That is about $-16 per day (pessimistic $-94).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/16 | 89 | 4 | 4.48 | -3.16 | 1.32 | -1.30 | -2.64 | 40 |
| 20261221/17 | 86 | 11 | 6.22 | -6.18 | 0.04 | -4.36 | -5.46 | 106 |
| 20261221/18 | 87 | 11 | 4.16 | -9.55 | -5.39 | -7.89 | -3.85 | 126 |
| 20261221/19 | 91 | 13 | 4.37 | -22.46 | -18.10 | -20.67 | -4.06 | 167 |
| 20261221/20 | 87 | 35 | 4.67 | 3.74 | 8.41 | 5.69 | -1.30 | 288 |
| 20261221/23 | 88 | 14 | 2.56 | -6.05 | -3.49 | -5.05 | -3.65 | 331 |
| 20261222/00 | 91 | 5 | 4.33 | 0.88 | 5.21 | 2.64 | -0.78 | 376 |
| 20261222/01 | 88 | 5 | 4.39 | -7.81 | -3.42 | -5.92 | +0.35 | 396 |
| 20261222/02 | 89 | 2 | 4.38 | -0.18 | 4.20 | 1.69 | +2.78 | 357 |
| 20261222/03 | 87 | 14 | 4.91 | -13.57 | -8.66 | -11.38 | -2.02 | 346 |
| 20261222/04 | 94 | 13 | 4.78 | -3.41 | 1.36 | -1.50 | -1.16 | 397 |
| 20261222/05 | 99 | 19 | 4.67 | -0.61 | 4.06 | 1.18 | -0.60 | 422 |
| 20261222/06 | 95 | 10 | 7.60 | -2.09 | 5.51 | 1.16 | -1.05 | 410 |
| 20261222/07 | 99 | 13 | 4.82 | -11.94 | -7.12 | -10.18 | -1.37 | 493 |
| 20261222/08 | 93 | 6 | 4.38 | 2.39 | 6.76 | 3.88 | -1.19 | 541 |
| 20261222/09 | 97 | 8 | 4.70 | -8.24 | -3.54 | -6.51 | -2.59 | 632 |
| 20261222/10 | 90 | 18 | 4.17 | -2.59 | 1.58 | -0.96 | -1.99 | 664 |
| 20261222/11 | 86 | 16 | 4.60 | -25.91 | -21.31 | -23.86 | -2.18 | 637 |
| 20261222/12 | 88 | 15 | 6.61 | -10.73 | -4.12 | -8.13 | -2.58 | 594 |
| 20261222/13 | 90 | 18 | 6.20 | -12.73 | -6.52 | -10.01 | -1.68 | 676 |
| 20261222/14 | 91 | 28 | 5.89 | -7.05 | -1.16 | -4.60 | -2.43 | 743 |
| 20261222/15 | 86 | 20 | 4.47 | 7.77 | 12.24 | 9.71 | -1.08 | 678 |
| 20261222/16 | 90 | 13 | 6.46 | 1.15 | 7.61 | 3.79 | -2.93 | 666 |
| 20261222/17 | 95 | 7 | 7.43 | 9.37 | 16.80 | 12.49 | -0.58 | 710 |
| 20261222/18 | 92 | 16 | 5.78 | -13.26 | -7.48 | -10.88 | -2.87 | 635 |
| 20261222/19 | 96 | 14 | 5.63 | -17.62 | -11.99 | -15.23 | -1.55 | 678 |
| 20261222/20 | 90 | 7 | 5.59 | -18.47 | -12.88 | -16.26 | -1.88 | 609 |
| 20261222/21 | 94 | 13 | 4.32 | -5.95 | -1.63 | -4.29 | -2.75 | 568 |
| 20261222/22 | 94 | 15 | 4.11 | -9.42 | -5.32 | -7.82 | -3.15 | 610 |
| 20261222/23 | 94 | 12 | 5.45 | 1.31 | 6.76 | 3.40 | -1.44 | 650 |
| 20261223/00 | 91 | 11 | 5.44 | -22.28 | -16.84 | -19.85 | -0.56 | 678 |
| 20261223/01 | 97 | 7 | 5.61 | -0.33 | 5.28 | 1.73 | -1.24 | 653 |
| 20261223/02 | 97 | 24 | 3.55 | -24.99 | -21.44 | -23.57 | -2.90 | 695 |
| 20261223/03 | 99 | 1 | 2.69 | -1.87 | 0.81 | -0.81 | -1.00 | 652 |
| 20261223/04 | 97 | 9 | 4.63 | 0.06 | 4.69 | 1.83 | -2.27 | 647 |
| 20261223/05 | 97 | 5 | 3.72 | 2.63 | 6.35 | 4.18 | -3.06 | 687 |
| 20261223/06 | 94 | 8 | 6.26 | -10.81 | -4.55 | -8.40 | -4.05 | 662 |
| 20261223/07 | 95 | 15 | 6.63 | -0.88 | 5.75 | 1.86 | -4.56 | 687 |
| 20261223/08 | 94 | 19 | 5.62 | -15.85 | -10.23 | -13.50 | -1.53 | 656 |
| 20261223/09 | 97 | 21 | 5.70 | -16.38 | -10.68 | -14.10 | -1.22 | 640 |
| 20261223/10 | 98 | 13 | 5.73 | -2.59 | 3.15 | -0.39 | -4.70 | 708 |
| 20261223/11 | 104 | 22 | 7.24 | -4.44 | 2.80 | -1.89 | -2.40 | 733 |
| 20261223/12 | 96 | 25 | 7.28 | 1.12 | 8.39 | 4.36 | -1.93 | 733 |
| 20261223/13 | 102 | 16 | 6.76 | -8.41 | -1.65 | -5.82 | +0.19 | 688 |
| 20261223/14 | 106 | 14 | 4.47 | 3.43 | 7.91 | 5.29 | -1.01 | 696 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will OpenAI be the best AI lab on the Vals RSI Index at the end of December 2026 | 0.09 | -22.17 | -22.08 |
| NATO downs another Russian drone by December 31? | 2.74 | -18.05 | -15.31 |
| Will Artemis III launch by December 31, 2027? | 2.17 | -10.60 | -8.43 |
| Will Trump's approval rating be between 37.0 and 37.4 on December 25, 2026? | 1.68 | -9.50 | -7.82 |
| Will it rain in Dallas, TX on December 22? | 1.20 | -8.41 | -7.21 |
| Israel military action against Lebanon on December 23? | 1.40 | -8.34 | -6.94 |
| Will it rain in Atlanta, GA on December 22? | 0.72 | -6.79 | -6.06 |
| Will open-weight models take between 60% and 65% of OpenRouter tokens the week o | 0.55 | -6.00 | -5.45 |
| CIRG publishes a second statement by January 31, 2027? | 2.56 | 1.20 | 3.75 |
| Will it rain in Tampa, FL on December 22? | 0.56 | 3.40 | 3.96 |
| Russia x Ukraine major prisoner exchange by December 31, 2026? | 1.32 | 2.65 | 3.97 |
| Will Xiaomi have the best Chinese AI model at the end of December 2026? | 1.82 | 3.79 | 5.62 |
| Will open-weight models take between 75% and 80% of OpenRouter tokens the week o | 1.11 | 4.92 | 6.03 |
| Will Ellie Cohanim be the next nominee for US Ambassador to the UN? | 0.62 | 5.76 | 6.38 |
| Pedro Sánchez out as PM of Spain by January 15, 2027? | 0.29 | 8.94 | 9.22 |
| Will Google be the second-best AI Agent Lab at the end of December 2026? | 1.02 | 12.66 | 13.68 |