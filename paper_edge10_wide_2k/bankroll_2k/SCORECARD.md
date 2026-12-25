# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 83 (83.4 h of data).
- **Reward:** $201.59 (pessimistic $64.98, optimistic $240.21).
- **Fill PnL** (marked to mid): $-150.56 on 320 fills, $6,892 traded.
- **Net:** $51.02, pessimistic $-85.59. That is about $15 per day (pessimistic $-25).
- **Hours with a positive net:** 49 of 83.

- **Open inventory now:** $615.27 across 14 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $44.12, pessimistic $-92.49. Inventory at liquidation $608.37 against $615.27 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +2.55% (pessimistic -4.28%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 26 markets with about $2,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.0 h of data).
- **Reward:** $48.52 (pessimistic $14.78, optimistic $56.69).
- **Fill PnL** (marked to mid): $-5.34 on 101 fills, $1,777 traded.
- **Net:** $43.19, pessimistic $9.44. That is about $43 per day (pessimistic $9).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 7.70 | -66.90 | -59.20 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.16 | -17.39 | -12.23 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 6.77 | -16.99 | -10.23 |
| Will Artemis III launch by June 30, 2027? | 0.69 | -9.19 | -8.50 |
| Will Thinking Machines Lab be acquired or acquihired before 2028? | 0.22 | -5.00 | -4.78 |
| Will Alphabet guide 2027 capex above $275B? | 0.50 | -4.50 | -4.00 |
| Will Catherine Pollard be the interim UN Secretary-General? | 0.91 | -4.57 | -3.66 |
| Will the average Ornn B200 rental price in December 2026 be above $8.20? | 5.31 | 0.00 | 5.31 |
| Will Trump sign the chip export bill from January 1 to 8? | 1.57 | 4.31 | 5.88 |
| Will Miloš Pavlović (former dean of FDU) be the next Prime Minister of Serbia? | 0.65 | 5.39 | 6.04 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 6.23 | 0.00 | 6.23 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.04 | 4.58 | 9.62 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 12.39 | 0.09 | 12.48 |
| Will Trump veto the chip export bill? | 1.84 | 14.59 | 16.43 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |