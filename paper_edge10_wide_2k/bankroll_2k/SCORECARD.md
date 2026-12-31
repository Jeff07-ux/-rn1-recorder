# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 196 (194.3 h of data).
- **Reward:** $542.92 (pessimistic $171.47, optimistic $639.48).
- **Fill PnL** (marked to mid): $-296.17 on 1,153 fills, $24,885 traded.
- **Net:** $246.74, pessimistic $-124.71. That is about $30 per day (pessimistic $-15).
- **Hours with a positive net:** 128 of 196.

- **Open inventory now:** $1,024.84 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $241.09, pessimistic $-130.36. Inventory at liquidation $1,019.19 against $1,024.84 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +12.34% (pessimistic -6.24%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 17 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (22.6 h of data).
- **Reward:** $57.59 (pessimistic $16.27, optimistic $62.36).
- **Fill PnL** (marked to mid): $5.05 on 180 fills, $4,610 traded.
- **Net:** $62.64, pessimistic $21.31. That is about $66 per day (pessimistic $23).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261230/05 | 20 | 4 | 2.29 | 0.29 | 2.58 | 1.05 | -1.35 | 838 |
| 20261230/06 | 17 | 3 | 2.05 | 4.36 | 6.41 | 4.78 | +1.12 | 840 |
| 20261230/07 | 17 | 6 | 2.17 | 6.23 | 8.40 | 6.75 | +0.44 | 821 |
| 20261230/08 | 17 | 8 | 3.09 | -0.92 | 2.17 | 0.26 | -0.53 | 925 |
| 20261230/09 | 18 | 5 | 2.41 | 0.17 | 2.58 | 1.17 | +0.79 | 823 |
| 20261230/10 | 19 | 6 | 0.91 | -5.86 | -4.95 | -5.65 | -0.43 | 1,007 |
| 20261230/11 | 18 | 6 | 2.31 | -3.05 | -0.74 | -2.50 | +0.79 | 925 |
| 20261230/12 | 20 | 9 | 1.83 | -1.51 | 0.31 | -1.15 | +0.48 | 980 |
| 20261230/13 | 18 | 2 | 1.62 | 3.27 | 4.88 | 3.70 | +0.65 | 975 |
| 20261230/14 | 20 | 4 | 3.79 | 1.60 | 5.39 | 2.45 | +0.67 | 1,083 |
| 20261230/15 | 17 | 28 | 2.30 | 6.95 | 9.25 | 7.61 | -1.16 | 1,233 |
| 20261230/16 | 19 | 22 | 2.74 | -6.28 | -3.54 | -5.32 | -0.71 | 841 |
| 20261230/17 | 22 | 10 | 4.97 | 2.05 | 7.03 | 3.54 | -0.55 | 1,032 |
| 20261230/18 | 20 | 6 | 4.73 | 0.08 | 4.81 | 1.13 | +0.08 | 795 |
| 20261230/19 | 22 | 5 | 2.46 | 1.48 | 3.94 | 2.24 | -0.41 | 917 |
| 20261230/20 | 20 | 10 | 2.84 | -1.81 | 1.03 | -1.05 | -0.19 | 993 |
| 20261230/21 | 17 | 1 | 0.51 | -1.69 | -1.18 | -1.53 | +0.50 | 991 |
| 20261231/00 | 17 | 6 | 1.31 | 6.84 | 8.15 | 7.23 | +1.20 | 786 |
| 20261231/01 | 17 | 7 | 2.33 | -8.30 | -5.97 | -7.50 | -0.75 | 897 |
| 20261231/02 | 17 | 21 | 2.07 | 5.31 | 7.38 | 6.03 | +0.23 | 1,025 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 13.89 | -68.18 | -54.29 |
| Next Grok Model (4.8+) released by December 31, 2026? | 1.31 | -27.04 | -25.74 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| Will the U.S. invade Cuba in 2026? | 1.21 | -24.10 | -22.89 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 10.71 | -26.78 | -16.07 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.16 | -17.39 | -12.23 |
| Will the ECB make no change to the deposit facility rate at the February meeting | 0.43 | -12.50 | -12.07 |
| Cuba declares state of war by January 31? | 1.25 | -13.00 | -11.75 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 12.39 | 0.09 | 12.48 |
| US x Iran effective ceasefire continues through December 31, 2026? | 4.64 | 9.36 | 14.00 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 10.15 | 9.87 | 20.02 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |
| Miguel Díaz-Canel out as President of Cuba by December 31? | 11.46 | 14.23 | 25.69 |
| Will OpenAI have the best AI model at the end of December 2026? | 3.50 | 22.64 | 26.14 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 19.52 | 8.45 | 27.97 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 20.30 | 14.38 | 34.68 |