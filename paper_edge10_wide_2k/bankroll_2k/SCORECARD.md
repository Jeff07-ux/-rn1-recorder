# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 154 (154.7 h of data).
- **Reward:** $416.90 (pessimistic $133.47, optimistic $493.33).
- **Fill PnL** (marked to mid): $-284.43 on 883 fills, $18,341 traded.
- **Net:** $132.47, pessimistic $-150.97. That is about $21 per day (pessimistic $-23).
- **Hours with a positive net:** 99 of 154.

- **Open inventory now:** $770.80 across 19 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $112.61, pessimistic $-170.83. Inventory at liquidation $750.94 against $770.80 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +6.62% (pessimistic -7.55%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 29 markets with about $3,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (24.1 h of data).
- **Reward:** $89.97 (pessimistic $28.29, optimistic $105.76).
- **Fill PnL** (marked to mid): $-67.56 on 266 fills, $4,953 traded.
- **Net:** $22.41, pessimistic $-39.27. That is about $22 per day (pessimistic $-39).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261228/11 | 21 | 33 | 6.96 | -0.35 | 6.61 | 1.65 | -0.26 | 933 |
| 20261228/12 | 21 | 8 | 4.45 | 7.86 | 12.31 | 9.40 | +0.10 | 979 |
| 20261228/13 | 21 | 4 | 1.90 | 20.21 | 22.11 | 20.52 | -2.80 | 824 |
| 20261228/14 | 25 | 15 | 2.96 | -0.35 | 2.61 | 0.53 | -0.89 | 882 |
| 20261228/15 | 23 | 12 | 1.37 | 3.29 | 4.66 | 3.77 | +0.52 | 641 |
| 20261228/16 | 25 | 3 | 1.70 | -2.48 | -0.78 | -1.95 | +0.97 | 681 |
| 20261228/17 | 27 | 3 | 2.87 | 6.85 | 9.72 | 7.95 | -0.28 | 749 |
| 20261228/18 | 28 | 9 | 4.80 | -1.57 | 3.23 | 0.33 | -1.75 | 929 |
| 20261228/19 | 27 | 6 | 6.02 | -10.70 | -4.67 | -8.05 | +0.29 | 999 |
| 20261228/20 | 30 | 1 | 2.69 | -5.25 | -2.56 | -4.05 | -4.50 | 959 |
| 20261228/21 | 28 | 4 | 3.07 | 5.77 | 8.84 | 6.91 | -1.05 | 697 |
| 20261228/22 | 27 | 8 | 4.45 | -1.53 | 2.92 | -0.48 | -0.36 | 956 |
| 20261228/23 | 27 | 7 | 3.66 | 0.37 | 4.03 | 1.64 | +0.95 | 833 |
| 20261229/00 | 29 | 16 | 4.14 | -36.15 | -32.01 | -34.43 | +0.75 | 771 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 13.89 | -68.18 | -54.29 |
| Next Grok Model (4.8+) released by December 31, 2026? | 1.31 | -28.36 | -27.05 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| Will the U.S. invade Cuba in 2026? | 1.21 | -24.10 | -22.89 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 10.71 | -26.99 | -16.28 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.16 | -17.39 | -12.23 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 6.77 | -16.99 | -10.23 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 4.44 | -13.81 | -9.37 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 5.54 | 4.58 | 10.12 |
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 2.91 | 7.88 | 10.79 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 12.39 | 0.09 | 12.48 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 9.19 | 4.96 | 14.15 |
| Will OpenAI have the best AI model at the end of December 2026? | 2.90 | 11.89 | 14.79 |
| Miguel Díaz-Canel out as President of Cuba by December 31? | 10.72 | 8.35 | 19.07 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 18.37 | 5.32 | 23.69 |