# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 124 (124.6 h of data).
- **Reward:** $309.45 (pessimistic $100.28, optimistic $369.45).
- **Fill PnL** (marked to mid): $-176.37 on 585 fills, $12,667 traded.
- **Net:** $133.08, pessimistic $-76.08. That is about $26 per day (pessimistic $-15).
- **Hours with a positive net:** 79 of 124.

- **Open inventory now:** $508.47 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $125.70, pessimistic $-83.46. Inventory at liquidation $501.09 against $508.47 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +6.65% (pessimistic -3.80%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 27 markets with about $2,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.2 h of data).
- **Reward:** $57.86 (pessimistic $17.42, optimistic $64.59).
- **Fill PnL** (marked to mid): $12.46 on 86 fills, $1,982 traded.
- **Net:** $70.32, pessimistic $29.88. That is about $70 per day (pessimistic $30).
- **Hours with a positive net:** 20 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261226/19 | 23 | 3 | 1.73 | 2.21 | 3.93 | 2.85 | -0.89 | 730 |
| 20261226/20 | 23 | 2 | 1.35 | -1.13 | 0.22 | -0.71 | +0.20 | 818 |
| 20261226/23 | 22 | 3 | 1.50 | 5.70 | 7.21 | 6.21 | +1.65 | 890 |
| 20261227/00 | 26 | 0 | 1.86 | 4.49 | 6.36 | 5.10 | +nan | 895 |
| 20261227/01 | 26 | 0 | 5.78 | -4.61 | 1.17 | -3.58 | +nan | 890 |
| 20261227/02 | 22 | 2 | 2.48 | 7.17 | 9.65 | 7.90 | -0.93 | 800 |
| 20261227/03 | 22 | 3 | 2.74 | 4.11 | 6.85 | 5.01 | -2.72 | 812 |
| 20261227/04 | 22 | 1 | 1.69 | -3.50 | -1.81 | -2.97 | +0.70 | 714 |
| 20261227/05 | 25 | 5 | 1.80 | -1.42 | 0.38 | -0.73 | +0.38 | 599 |
| 20261227/06 | 24 | 1 | 2.03 | -3.23 | -1.20 | -2.65 | +0.00 | 602 |
| 20261227/07 | 27 | 2 | 2.35 | -0.76 | 1.60 | -0.22 | -1.00 | 685 |
| 20261227/08 | 30 | 6 | 5.16 | 1.19 | 6.35 | 3.28 | +0.24 | 752 |
| 20261227/09 | 27 | 10 | 3.15 | 2.88 | 6.03 | 3.43 | -2.22 | 699 |
| 20261227/10 | 26 | 8 | 1.30 | 1.60 | 2.91 | 2.15 | -0.56 | 537 |
| 20261227/11 | 27 | 6 | 1.59 | -5.27 | -3.68 | -4.91 | -0.45 | 468 |
| 20261227/12 | 27 | 10 | 2.85 | 6.69 | 9.54 | 7.19 | -0.25 | 505 |
| 20261227/13 | 27 | 1 | 3.46 | -2.18 | 1.28 | -1.33 | -0.20 | 508 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 13.89 | -68.01 | -54.12 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| Will the U.S. invade Cuba in 2026? | 1.21 | -24.10 | -22.89 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.16 | -17.39 | -12.23 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 6.81 | -17.22 | -10.41 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 6.77 | -16.99 | -10.23 |
| Will Artemis III launch by June 30, 2027? | 0.69 | -9.19 | -8.50 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 3.28 | -8.20 | -4.92 |
| Marco Rubio Republican nomination odds runner-up on December 31? | 6.90 | 0.00 | 6.90 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 5.17 | 2.64 | 7.80 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.32 | 4.58 | 9.90 |
| Will OpenAI have the best AI model at the end of December 2026? | 1.80 | 8.59 | 10.39 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 8.19 | 3.19 | 11.38 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 12.39 | 0.09 | 12.48 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |
| Will Trump veto the chip export bill? | 3.17 | 20.96 | 24.14 |