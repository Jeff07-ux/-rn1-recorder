# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 107 (107.5 h of data).
- **Reward:** $266.60 (pessimistic $88.20, optimistic $324.93).
- **Fill PnL** (marked to mid): $-190.31 on 522 fills, $11,432 traded.
- **Net:** $76.29, pessimistic $-102.11. That is about $17 per day (pessimistic $-23).
- **Hours with a positive net:** 65 of 107.

- **Open inventory now:** $892.82 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $66.85, pessimistic $-111.55. Inventory at liquidation $883.38 against $892.82 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +3.81% (pessimistic -5.11%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 21 markets with about $2,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.2 h of data).
- **Reward:** $65.02 (pessimistic $23.23, optimistic $84.72).
- **Fill PnL** (marked to mid): $-39.75 on 202 fills, $4,540 traded.
- **Net:** $25.27, pessimistic $-16.52. That is about $25 per day (pessimistic $-16).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261225/03 | 21 | 0 | 2.30 | -4.76 | -2.47 | -4.44 | +nan | 612 |
| 20261225/04 | 23 | 0 | 2.47 | -6.20 | -3.74 | -5.77 | +nan | 606 |
| 20261225/05 | 22 | 5 | 2.52 | 6.46 | 8.97 | 7.08 | +0.15 | 635 |
| 20261225/06 | 20 | 4 | 2.17 | 8.00 | 10.17 | 8.51 | -0.41 | 597 |
| 20261225/07 | 22 | 3 | 1.44 | -0.73 | 0.72 | -0.26 | +0.00 | 587 |
| 20261225/08 | 24 | 1 | 1.43 | 2.46 | 3.89 | 2.89 | -1.50 | 579 |
| 20261225/09 | 23 | 6 | 1.81 | -1.50 | 0.31 | -0.93 | -1.61 | 623 |
| 20261225/10 | 23 | 0 | 1.77 | -4.16 | -2.39 | -3.62 | +nan | 619 |
| 20261225/11 | 25 | 1 | 1.41 | -0.84 | 0.57 | -0.28 | +0.85 | 621 |
| 20261225/12 | 23 | 1 | 2.12 | 4.02 | 6.14 | 4.64 | -1.00 | 601 |
| 20261225/13 | 23 | 0 | 1.79 | -0.42 | 1.38 | 0.27 | +nan | 597 |
| 20261225/14 | 19 | 0 | 1.12 | 0.02 | 1.14 | 0.48 | +nan | 597 |
| 20261225/17 | 27 | 8 | 1.00 | 17.68 | 18.68 | 17.98 | +0.15 | 615 |
| 20261225/18 | 26 | 0 | 1.49 | -0.17 | 1.32 | 0.36 | +nan | 615 |
| 20261225/19 | 17 | 1 | 1.49 | 1.73 | 3.22 | 2.22 | +0.10 | 653 |
| 20261225/20 | 17 | 4 | 1.95 | -3.58 | -1.63 | -2.99 | +0.30 | 550 |
| 20261225/21 | 15 | 1 | 2.26 | 3.14 | 5.39 | 3.90 | +0.25 | 543 |
| 20261225/22 | 15 | 29 | 2.73 | -7.45 | -4.71 | -6.41 | -3.38 | 583 |
| 20261225/23 | 18 | 15 | 2.57 | 14.43 | 17.00 | 15.32 | -0.34 | 680 |
| 20261226/00 | 15 | 17 | 3.70 | -7.91 | -4.20 | -6.69 | -0.89 | 750 |
| 20261226/01 | 16 | 4 | 3.00 | -0.25 | 2.74 | 0.75 | -2.02 | 571 |
| 20261226/02 | 18 | 8 | 6.95 | 0.28 | 7.22 | 3.35 | -0.09 | 801 |
| 20261226/03 | 15 | 22 | 2.76 | -0.69 | 2.07 | 0.50 | +0.11 | 884 |
| 20261226/04 | 18 | 4 | 2.41 | -3.55 | -1.14 | -2.84 | +0.23 | 789 |
| 20261226/05 | 18 | 10 | 2.33 | 9.66 | 11.99 | 10.50 | -0.17 | 841 |
| 20261226/06 | 17 | 8 | 4.43 | 6.74 | 11.17 | 8.13 | +0.69 | 919 |
| 20261226/07 | 17 | 41 | 3.56 | -48.07 | -44.52 | -46.72 | -0.20 | 573 |
| 20261226/08 | 23 | 3 | 2.67 | 8.43 | 11.10 | 9.20 | +0.65 | 543 |
| 20261226/09 | 22 | 5 | 1.15 | -6.51 | -5.36 | -6.08 | -0.36 | 400 |
| 20261226/10 | 23 | 6 | 2.92 | 0.67 | 3.59 | 1.66 | +0.77 | 425 |
| 20261226/11 | 23 | 1 | 3.13 | -5.32 | -2.19 | -4.17 | +0.45 | 419 |
| 20261226/12 | 21 | 1 | 2.30 | -2.05 | 0.25 | -1.35 | +0.60 | 411 |
| 20261226/13 | 21 | 0 | 1.97 | 2.02 | 3.98 | 2.62 | +nan | 413 |
| 20261226/14 | 23 | 10 | 2.52 | -0.36 | 2.16 | 0.54 | -2.76 | 512 |
| 20261226/15 | 23 | 3 | 1.04 | 5.12 | 6.16 | 5.51 | +0.25 | 537 |
| 20261226/16 | 25 | 3 | 2.16 | 3.77 | 5.93 | 4.74 | +1.18 | 617 |
| 20261226/17 | 21 | 5 | 3.24 | -2.30 | 0.94 | -1.17 | -0.25 | 808 |
| 20261226/18 | 21 | 1 | 1.78 | -7.68 | -5.89 | -7.04 | -0.40 | 893 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 11.22 | -72.47 | -61.25 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| Will the U.S. invade Cuba in 2026? | 1.21 | -24.10 | -22.89 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 2.87 | -17.22 | -14.35 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.16 | -17.39 | -12.23 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 6.77 | -16.99 | -10.23 |
| Will Artemis III launch by June 30, 2027? | 0.69 | -9.19 | -8.50 |
| Will Thinking Machines Lab be acquired or acquihired before 2028? | 0.22 | -5.00 | -4.78 |
| Will Miloš Pavlović (former dean of FDU) be the next Prime Minister of Serbia? | 0.65 | 5.39 | 6.04 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 6.23 | 0.00 | 6.23 |
| Marco Rubio Republican nomination odds runner-up on December 31? | 6.90 | 0.00 | 6.90 |
| Will OpenAI have the best AI model at the end of December 2026? | 1.14 | 6.08 | 7.22 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.04 | 4.58 | 9.62 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 12.39 | 0.09 | 12.48 |
| Will Trump veto the chip export bill? | 2.43 | 15.97 | 18.40 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |