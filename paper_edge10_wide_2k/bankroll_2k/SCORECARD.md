# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 48 (48.3 h of data).
- **Reward:** $127.77 (pessimistic $41.37, optimistic $153.28).
- **Fill PnL** (marked to mid): $-117.12 on 208 fills, $4,875 traded.
- **Net:** $10.65, pessimistic $-75.75. That is about $5 per day (pessimistic $-38).
- **Hours with a positive net:** 28 of 48.

- **Open inventory now:** $689.03 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-1.59, pessimistic $-87.99. Inventory at liquidation $676.79 against $689.03 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +0.53% (pessimistic -3.79%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 23 markets with about $2,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $59.88 (pessimistic $20.17, optimistic $71.15).
- **Fill PnL** (marked to mid): $-85.73 on 81 fills, $1,975 traded.
- **Net:** $-25.86, pessimistic $-65.57. That is about $-26 per day (pessimistic $-65).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/03 | 18 | 2 | 2.00 | -2.06 | -0.07 | -1.21 | -4.60 | 90 |
| 20261222/04 | 20 | 5 | 2.05 | -2.87 | -0.83 | -2.16 | -1.45 | 181 |
| 20261222/05 | 19 | 1 | 2.33 | 0.20 | 2.54 | 0.93 | +1.50 | 182 |
| 20261222/06 | 17 | 0 | 5.35 | -1.05 | 4.30 | 0.27 | +nan | 181 |
| 20261222/07 | 21 | 2 | 3.90 | 0.43 | 4.33 | 1.82 | -0.35 | 274 |
| 20261222/08 | 18 | 1 | 4.04 | -0.28 | 3.75 | 1.05 | +0.50 | 274 |
| 20261222/09 | 19 | 2 | 2.03 | -1.65 | 0.38 | -0.93 | +0.50 | 280 |
| 20261222/10 | 18 | 9 | 2.28 | -11.22 | -8.94 | -10.50 | -0.36 | 345 |
| 20261222/11 | 17 | 1 | 2.11 | -0.56 | 1.54 | 0.01 | -0.40 | 374 |
| 20261222/12 | 17 | 0 | 2.63 | -0.16 | 2.47 | 0.46 | +nan | 372 |
| 20261222/13 | 17 | 5 | 1.83 | -5.13 | -3.30 | -4.61 | +0.00 | 640 |
| 20261222/14 | 13 | 4 | 0.82 | 0.81 | 1.63 | 1.13 | +0.45 | 456 |
| 20261222/15 | 14 | 5 | 1.34 | 1.30 | 2.63 | 1.86 | +0.53 | 358 |
| 20261222/16 | 19 | 8 | 3.94 | -7.27 | -3.33 | -5.87 | -0.48 | 632 |
| 20261222/17 | 19 | 1 | 3.67 | -5.56 | -1.88 | -4.26 | -0.00 | 449 |
| 20261222/18 | 21 | 14 | 4.78 | 7.24 | 12.02 | 8.61 | -0.18 | 452 |
| 20261222/19 | 16 | 4 | 2.10 | -0.38 | 1.71 | 0.33 | +0.46 | 444 |
| 20261222/20 | 17 | 2 | 2.92 | 2.65 | 5.56 | 3.64 | +0.45 | 457 |
| 20261222/21 | 17 | 23 | 2.63 | -2.20 | 0.42 | -1.37 | -1.06 | 438 |
| 20261222/22 | 16 | 4 | 5.79 | 3.73 | 9.52 | 4.70 | +0.56 | 445 |
| 20261222/23 | 18 | 0 | 2.47 | -3.54 | -1.06 | -2.80 | +nan | 439 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 2.36 | -67.58 | -65.22 |
| Will Artemis III launch by June 30, 2027? | 0.69 | -9.19 | -8.50 |
| US x Iran effective ceasefire continues through December 25, 2026? | 2.95 | -8.69 | -5.73 |
| Will Thinking Machines Lab be acquired or acquihired before 2028? | 0.22 | -5.00 | -4.78 |
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 1.91 | -6.52 | -4.60 |
| Will Catherine Pollard be the interim UN Secretary-General? | 0.91 | -4.57 | -3.66 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.72 | -4.00 | -3.28 |
| Will Borja Sanjuán be the next Secretary-General of the PSOE? | 0.47 | -2.09 | -1.62 |
| Will Anthropic have the best AI model at the end of December 2026? | 0.46 | 4.00 | 4.46 |
| Will Trump sign the chip export bill from January 1 to 8? | 1.18 | 3.68 | 4.87 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 10.36 | -4.45 | 5.90 |
| Will Miloš Pavlović (former dean of FDU) be the next Prime Minister of Serbia? | 0.65 | 5.39 | 6.04 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 6.70 | -0.58 | 6.11 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 6.23 | 0.00 | 6.23 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 7.06 | 0.00 | 7.06 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.04 | 4.58 | 9.62 |