# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 176 (175.7 h of data).
- **Reward:** $494.20 (pessimistic $157.43, optimistic $586.92).
- **Fill PnL** (marked to mid): $-305.39 on 984 fills, $20,562 traded.
- **Net:** $188.81, pessimistic $-147.97. That is about $26 per day (pessimistic $-20).
- **Hours with a positive net:** 113 of 176.

- **Open inventory now:** $807.99 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $182.89, pessimistic $-153.89. Inventory at liquidation $802.07 against $807.99 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +9.44% (pessimistic -7.40%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 19 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (23.0 h of data).
- **Reward:** $85.09 (pessimistic $26.94, optimistic $104.16).
- **Fill PnL** (marked to mid): $-56.73 on 124 fills, $2,427 traded.
- **Net:** $28.36, pessimistic $-29.79. That is about $30 per day (pessimistic $-31).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261229/01 | 30 | 11 | 3.02 | -0.71 | 2.31 | 0.32 | -4.13 | 678 |
| 20261229/02 | 30 | 5 | 2.45 | -3.04 | -0.60 | -2.29 | -2.80 | 900 |
| 20261229/03 | 24 | 12 | 11.06 | 3.35 | 14.41 | 6.80 | -0.98 | 844 |
| 20261229/04 | 24 | 29 | 10.30 | -13.12 | -2.82 | -9.09 | -0.70 | 702 |
| 20261229/05 | 22 | 0 | 0.74 | -1.31 | -0.57 | -1.07 | +nan | 701 |
| 20261229/06 | 20 | 2 | 5.59 | -1.82 | 3.77 | -0.88 | +0.35 | 715 |
| 20261229/07 | 19 | 3 | 2.18 | 0.16 | 2.34 | 1.02 | +0.87 | 794 |
| 20261229/08 | 23 | 3 | 5.91 | -0.97 | 4.94 | 0.50 | +0.25 | 792 |
| 20261229/09 | 23 | 4 | 3.77 | 3.86 | 7.63 | 4.70 | +0.52 | 826 |
| 20261229/10 | 21 | 2 | 4.82 | -1.76 | 3.06 | -0.82 | +1.06 | 850 |
| 20261229/11 | 20 | 0 | 0.84 | 2.93 | 3.77 | 3.08 | +nan | 853 |
| 20261229/18 | 16 | 3 | 0.54 | 4.75 | 5.29 | 4.88 | +1.35 | 992 |
| 20261229/19 | 21 | 0 | 2.65 | -2.98 | -0.33 | -1.91 | +nan | 914 |
| 20261229/20 | 21 | 2 | 5.07 | -0.53 | 4.54 | 1.74 | +1.00 | 984 |
| 20261229/21 | 19 | 4 | 3.14 | -5.71 | -2.57 | -4.43 | -0.26 | 887 |
| 20261229/22 | 20 | 0 | 1.46 | 3.33 | 4.78 | 3.83 | +nan | 891 |
| 20261229/23 | 20 | 10 | 2.45 | -2.45 | -0.01 | -1.39 | +0.24 | 901 |
| 20261230/00 | 18 | 0 | 2.45 | -0.74 | 1.70 | -0.05 | +nan | 900 |
| 20261230/01 | 21 | 2 | 1.98 | 2.08 | 4.06 | 2.57 | +0.55 | 721 |
| 20261230/02 | 22 | 9 | 4.08 | 0.41 | 4.48 | 1.15 | -0.51 | 817 |
| 20261230/03 | 21 | 0 | 1.56 | -2.01 | -0.45 | -1.47 | +nan | 815 |
| 20261230/04 | 19 | 0 | 1.26 | -4.65 | -3.39 | -4.19 | +nan | 808 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 13.89 | -68.18 | -54.29 |
| Next Grok Model (4.8+) released by December 31, 2026? | 1.31 | -27.04 | -25.74 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| Will the U.S. invade Cuba in 2026? | 1.21 | -24.10 | -22.89 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 10.71 | -26.78 | -16.07 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.16 | -17.39 | -12.23 |
| Cuba declares state of war by January 31? | 1.25 | -13.00 | -11.75 |
| Will the average Ornn H200 rental price in December 2026 be above $5.75? | 6.77 | -16.99 | -10.23 |
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 3.14 | 7.75 | 10.89 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 12.39 | 0.09 | 12.48 |
| Will OpenAI have the best AI model at the end of December 2026? | 3.03 | 11.89 | 14.91 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 10.07 | 9.75 | 19.82 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |
| Miguel Díaz-Canel out as President of Cuba by December 31? | 11.26 | 12.37 | 23.63 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 19.06 | 5.40 | 24.45 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 20.30 | 14.38 | 34.68 |