# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 140 (140.7 h of data).
- **Reward:** $365.86 (pessimistic $115.68, optimistic $426.14).
- **Fill PnL** (marked to mid): $-270.40 on 754 fills, $16,036 traded.
- **Net:** $95.46, pessimistic $-154.71. That is about $16 per day (pessimistic $-26).
- **Hours with a positive net:** 89 of 140.

- **Open inventory now:** $1,002.39 across 17 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $83.02, pessimistic $-167.15. Inventory at liquidation $989.95 against $1,002.39 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +4.77% (pessimistic -7.74%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 20 markets with about $2,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $78.31 (pessimistic $21.41, optimistic $77.63).
- **Fill PnL** (marked to mid): $-93.09 on 213 fills, $4,220 traded.
- **Net:** $-14.79, pessimistic $-71.69. That is about $-15 per day (pessimistic $-71).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261227/14 | 24 | 2 | 3.86 | 2.30 | 6.17 | 3.39 | -1.40 | 504 |
| 20261227/15 | 24 | 0 | 1.40 | -0.34 | 1.06 | 0.06 | +nan | 503 |
| 20261227/16 | 25 | 0 | 1.89 | 1.10 | 2.99 | 1.51 | +nan | 500 |
| 20261227/17 | 24 | 2 | 3.82 | 0.64 | 4.46 | 1.66 | +0.17 | 502 |
| 20261227/18 | 24 | 13 | 3.66 | -36.53 | -32.87 | -35.40 | -1.83 | 788 |
| 20261227/19 | 25 | 15 | 2.84 | -7.68 | -4.83 | -6.83 | -1.04 | 805 |
| 20261227/20 | 22 | 28 | 3.54 | 11.35 | 14.89 | 12.15 | -1.47 | 891 |
| 20261227/21 | 23 | 9 | 4.25 | 2.71 | 6.96 | 3.46 | -0.18 | 756 |
| 20261227/22 | 23 | 9 | 3.43 | -4.13 | -0.70 | -3.31 | -0.17 | 765 |
| 20261227/23 | 25 | 11 | 4.89 | 5.58 | 10.47 | 6.44 | -0.06 | 735 |
| 20261228/00 | 26 | 10 | 4.38 | -3.08 | 1.31 | -1.92 | -1.50 | 759 |
| 20261228/01 | 24 | 4 | 2.62 | -1.03 | 1.58 | -0.17 | +0.01 | 908 |
| 20261228/02 | 22 | 3 | 0.59 | -4.08 | -3.49 | -3.90 | -1.46 | 993 |
| 20261228/08 | 23 | 33 | 9.55 | -11.30 | -1.75 | -8.00 | -1.37 | 973 |
| 20261228/09 | 20 | 18 | 1.90 | -55.98 | -54.09 | -55.33 | +0.29 | 906 |
| 20261228/10 | 20 | 12 | 3.78 | 6.44 | 10.22 | 7.58 | +0.38 | 1,002 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 13.89 | -68.04 | -54.16 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 10.45 | -45.72 | -35.27 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| Will the U.S. invade Cuba in 2026? | 1.21 | -24.10 | -22.89 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.16 | -17.39 | -12.23 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 6.77 | -16.99 | -10.23 |
| Will Artemis III launch by June 30, 2027? | 0.69 | -9.19 | -8.50 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 3.56 | -11.20 | -7.65 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 7.62 | 1.56 | 9.18 |
| Will the Houthis successfully target shipping by December 31, 2026? | 2.75 | 6.58 | 9.33 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.54 | 4.58 | 10.12 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 12.39 | 0.09 | 12.48 |
| Miguel Díaz-Canel out as President of Cuba by December 31? | 9.02 | 4.24 | 13.26 |
| Will OpenAI have the best AI model at the end of December 2026? | 2.23 | 11.89 | 14.12 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.19 | 1.05 | 15.24 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |