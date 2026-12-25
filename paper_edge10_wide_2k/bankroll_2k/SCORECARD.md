# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 69 (69.4 h of data).
- **Reward:** $176.75 (pessimistic $57.95, optimistic $211.14).
- **Fill PnL** (marked to mid): $-170.43 on 291 fills, $6,388 traded.
- **Net:** $6.33, pessimistic $-112.47. That is about $2 per day (pessimistic $-39).
- **Hours with a positive net:** 38 of 69.

- **Open inventory now:** $616.47 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-12.95, pessimistic $-131.75. Inventory at liquidation $597.19 against $616.47 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +0.32% (pessimistic -5.62%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 24 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $56.17 (pessimistic $19.58, optimistic $69.62).
- **Fill PnL** (marked to mid): $-56.65 on 97 fills, $1,683 traded.
- **Net:** $-0.48, pessimistic $-37.07. That is about $-0 per day (pessimistic $-37).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/00 | 18 | 16 | 2.81 | 2.09 | 4.90 | 3.08 | -0.05 | 464 |
| 20261223/01 | 20 | 9 | 2.68 | -8.08 | -5.41 | -7.12 | -2.73 | 557 |
| 20261223/02 | 20 | 9 | 1.41 | 2.18 | 3.58 | 2.73 | +2.43 | 542 |
| 20261223/03 | 25 | 0 | 1.13 | -1.91 | -0.78 | -1.55 | +nan | 540 |
| 20261223/04 | 25 | 4 | 1.48 | -6.90 | -5.41 | -6.46 | -4.75 | 538 |
| 20261223/05 | 24 | 1 | 2.37 | -2.21 | 0.16 | -1.74 | -0.90 | 446 |
| 20261223/06 | 22 | 14 | 3.28 | -1.30 | 1.98 | -0.49 | -1.12 | 494 |
| 20261223/07 | 23 | 4 | 2.68 | 6.18 | 8.86 | 7.02 | +0.67 | 353 |
| 20261223/08 | 24 | 3 | 2.23 | -4.68 | -2.45 | -4.03 | -0.65 | 430 |
| 20261223/09 | 24 | 6 | 2.87 | -2.65 | 0.22 | -1.74 | -0.90 | 469 |
| 20261223/10 | 25 | 2 | 2.00 | -4.20 | -2.21 | -3.54 | -1.33 | 558 |
| 20261223/11 | 25 | 2 | 3.39 | 3.17 | 6.57 | 3.97 | +1.50 | 570 |
| 20261223/12 | 24 | 4 | 1.85 | -7.45 | -5.60 | -6.84 | -3.44 | 652 |
| 20261223/13 | 22 | 4 | 1.88 | -12.50 | -10.62 | -11.50 | -2.96 | 839 |
| 20261223/14 | 24 | 2 | 1.74 | 4.36 | 6.10 | 4.88 | +0.48 | 974 |
| 20261223/15 | 23 | 1 | 1.44 | -30.83 | -29.39 | -30.36 | -3.00 | 859 |
| 20261223/16 | 22 | 4 | 1.81 | -3.64 | -1.83 | -2.79 | -0.90 | 908 |
| 20261223/17 | 23 | 0 | 1.50 | -3.75 | -2.25 | -3.17 | +nan | 904 |
| 20261223/18 | 25 | 3 | 3.02 | -1.07 | 1.95 | -0.24 | +0.15 | 930 |
| 20261223/19 | 24 | 3 | 1.65 | -3.68 | -2.04 | -3.02 | -0.50 | 980 |
| 20261223/20 | 25 | 3 | 2.99 | 1.88 | 4.87 | 2.79 | +0.19 | 1,035 |
| 20261223/21 | 24 | 5 | 6.26 | 1.47 | 7.73 | 3.68 | +0.52 | 988 |
| 20261223/22 | 24 | 1 | 4.91 | 1.75 | 6.66 | 3.44 | -1.00 | 1,030 |
| 20261223/23 | 22 | 1 | 2.20 | -14.43 | -12.23 | -13.52 | +1.50 | 1,003 |
| 20261224/00 | 22 | 8 | 3.94 | -7.04 | -3.10 | -5.33 | +0.14 | 899 |
| 20261224/01 | 23 | 3 | 0.80 | 2.37 | 3.17 | 2.67 | +1.05 | 768 |
| 20261224/02 | 23 | 3 | 2.45 | 1.32 | 3.78 | 2.32 | +0.69 | 689 |
| 20261224/03 | 25 | 0 | 3.30 | -0.92 | 2.38 | 0.56 | +nan | 688 |
| 20261224/04 | 24 | 2 | 3.04 | 1.59 | 4.63 | 2.63 | -0.77 | 699 |
| 20261224/05 | 26 | 1 | 2.82 | -6.57 | -3.75 | -5.82 | -0.75 | 698 |
| 20261224/06 | 23 | 1 | 3.95 | -2.27 | 1.68 | -0.94 | -0.50 | 645 |
| 20261224/10 | 24 | 0 | 1.33 | -5.53 | -4.20 | -5.09 | +nan | 639 |
| 20261224/11 | 25 | 2 | 1.56 | -0.88 | 0.69 | -0.34 | +0.50 | 635 |
| 20261224/12 | 20 | 0 | 1.50 | -2.20 | -0.69 | -1.66 | +nan | 633 |
| 20261224/13 | 21 | 1 | 1.09 | -2.42 | -1.33 | -1.93 | +0.25 | 544 |
| 20261224/14 | 23 | 2 | 2.20 | -8.31 | -6.11 | -7.61 | +1.95 | 490 |
| 20261224/15 | 23 | 0 | 3.12 | -13.69 | -10.56 | -12.71 | +nan | 477 |
| 20261224/16 | 24 | 2 | 1.37 | 13.08 | 14.46 | 13.66 | +1.70 | 674 |
| 20261224/17 | 22 | 5 | 2.54 | 4.93 | 7.48 | 5.76 | -3.48 | 792 |
| 20261224/18 | 21 | 0 | 1.87 | -4.17 | -2.30 | -3.47 | +nan | 788 |
| 20261224/19 | 20 | 10 | 1.02 | -15.80 | -14.78 | -15.41 | +0.71 | 771 |
| 20261224/20 | 20 | 0 | 1.39 | -2.31 | -0.92 | -1.78 | +nan | 767 |
| 20261224/21 | 22 | 3 | 2.67 | -0.35 | 2.32 | 0.19 | -0.45 | 1,132 |
| 20261224/22 | 20 | 30 | 3.42 | -11.42 | -8.00 | -10.48 | -0.62 | 599 |
| 20261224/23 | 23 | 4 | 2.96 | 2.77 | 5.73 | 3.59 | +0.42 | 511 |
| 20261225/00 | 21 | 6 | 2.19 | -5.18 | -2.99 | -4.45 | -0.92 | 427 |
| 20261225/01 | 23 | 5 | 3.19 | 1.78 | 4.97 | 3.16 | -9.37 | 506 |
| 20261225/02 | 24 | 9 | 2.44 | 4.54 | 6.98 | 5.44 | -5.87 | 616 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 6.04 | -71.39 | -65.35 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| US x Iran effective ceasefire continues through December 25, 2026? | 4.34 | -14.76 | -10.42 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 6.77 | -16.99 | -10.23 |
| US strike on Cuba by December 31? | 3.84 | -13.31 | -9.48 |
| Will Artemis III launch by June 30, 2027? | 0.69 | -9.19 | -8.50 |
| Will Thinking Machines Lab be acquired or acquihired before 2028? | 0.22 | -5.00 | -4.78 |
| Will Catherine Pollard be the interim UN Secretary-General? | 0.91 | -4.57 | -3.66 |
| Will Édouard Philippe win the most votes in the first round of the 2027 French p | 4.56 | 0.00 | 4.56 |
| Will Anthropic have the best AI model at the end of December 2026? | 0.91 | 4.00 | 4.91 |
| Will Trump sign the chip export bill from January 1 to 8? | 1.51 | 4.31 | 5.82 |
| Will Miloš Pavlović (former dean of FDU) be the next Prime Minister of Serbia? | 0.65 | 5.39 | 6.04 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 6.23 | 0.00 | 6.23 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.04 | 4.58 | 9.62 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 12.39 | 0.09 | 12.48 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |