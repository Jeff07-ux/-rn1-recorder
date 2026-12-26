# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 100 (100.5 h of data).
- **Reward:** $251.59 (pessimistic $82.87, optimistic $304.87).
- **Fill PnL** (marked to mid): $-188.83 on 499 fills, $10,685 traded.
- **Net:** $62.76, pessimistic $-105.97. That is about $15 per day (pessimistic $-25).
- **Hours with a positive net:** 59 of 100.

- **Open inventory now:** $418.96 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $54.31, pessimistic $-114.42. Inventory at liquidation $410.51 against $418.96 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +3.14% (pessimistic -5.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.0 h of data).
- **Reward:** $60.71 (pessimistic $21.57, optimistic $79.82).
- **Fill PnL** (marked to mid): $-22.13 on 189 fills, $3,897 traded.
- **Net:** $38.58, pessimistic $-0.56. That is about $39 per day (pessimistic $-1).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 10.15 | -63.26 | -53.10 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| Will the U.S. invade Cuba in 2026? | 1.21 | -24.10 | -22.89 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 2.87 | -17.22 | -14.35 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.16 | -17.39 | -12.23 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 6.77 | -16.99 | -10.23 |
| Will Artemis III launch by June 30, 2027? | 0.69 | -9.19 | -8.50 |
| Will Thinking Machines Lab be acquired or acquihired before 2028? | 0.22 | -5.00 | -4.78 |
| Will Miloš Pavlović (former dean of FDU) be the next Prime Minister of Serbia? | 0.65 | 5.39 | 6.04 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 6.95 | -0.83 | 6.12 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 6.23 | 0.00 | 6.23 |
| Marco Rubio Republican nomination odds runner-up on December 31? | 6.90 | 0.00 | 6.90 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.04 | 4.58 | 9.62 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 12.39 | 0.09 | 12.48 |
| Will Trump veto the chip export bill? | 1.98 | 14.59 | 16.57 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |