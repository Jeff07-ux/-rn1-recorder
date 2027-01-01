# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 216 (213.5 h of data).
- **Reward:** $590.09 (pessimistic $186.37, optimistic $698.38).
- **Fill PnL** (marked to mid): $-337.08 on 1,273 fills, $27,717 traded.
- **Net:** $253.00, pessimistic $-150.72. That is about $28 per day (pessimistic $-17).
- **Hours with a positive net:** 143 of 216.

- **Open inventory now:** $337.56 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $246.31, pessimistic $-157.42. Inventory at liquidation $330.86 against $337.56 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +12.65% (pessimistic -7.54%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (22.3 h of data).
- **Reward:** $53.38 (pessimistic $16.97, optimistic $67.94).
- **Fill PnL** (marked to mid): $-38.75 on 155 fills, $4,076 traded.
- **Net:** $14.64, pessimistic $-21.77. That is about $16 per day (pessimistic $-23).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/03 | 16 | 20 | 4.49 | -5.16 | -0.66 | -4.66 | -0.15 | 799 |
| 20261231/04 | 16 | 11 | 4.54 | -11.93 | -7.38 | -10.70 | +0.52 | 982 |
| 20261231/05 | 14 | 6 | 2.48 | -22.76 | -20.29 | -22.43 | +0.10 | 670 |
| 20261231/06 | 17 | 6 | 1.42 | 4.42 | 5.84 | 4.77 | +0.79 | 852 |
| 20261231/07 | 15 | 0 | 1.71 | 1.83 | 3.53 | 2.28 | +nan | 854 |
| 20261231/08 | 14 | 2 | 1.58 | 1.88 | 3.46 | 2.31 | -0.56 | 836 |
| 20261231/09 | 15 | 10 | 1.57 | 4.55 | 6.11 | 5.08 | +0.62 | 751 |
| 20261231/10 | 17 | 4 | 1.76 | 3.14 | 4.90 | 3.76 | +0.19 | 901 |
| 20261231/11 | 15 | 17 | 2.09 | -0.26 | 1.83 | 0.51 | +0.38 | 912 |
| 20261231/12 | 15 | 3 | 2.09 | 0.46 | 2.55 | 0.93 | +0.32 | 828 |
| 20261231/13 | 17 | 3 | 2.32 | 0.28 | 2.60 | 0.95 | +0.37 | 443 |
| 20261231/14 | 18 | 1 | 1.11 | -0.78 | 0.33 | -0.47 | -0.10 | 524 |
| 20261231/15 | 18 | 2 | 1.33 | 2.17 | 3.49 | 2.62 | +0.97 | 347 |
| 20261231/16 | 18 | 0 | 1.23 | -0.55 | 0.68 | -0.16 | +nan | 347 |
| 20261231/17 | 17 | 1 | 2.04 | -2.15 | -0.11 | -1.27 | -0.50 | 435 |
| 20261231/18 | 16 | 0 | 2.61 | -1.05 | 1.56 | 0.12 | +nan | 434 |
| 20261231/19 | 16 | 1 | 3.25 | 9.86 | 13.11 | 11.17 | -9.50 | 381 |
| 20261231/20 | 17 | 3 | 3.39 | 9.87 | 13.26 | 11.34 | +1.76 | 475 |
| 20261231/21 | 16 | 5 | 3.66 | 2.94 | 6.60 | 4.43 | +0.90 | 487 |
| 20261231/22 | 14 | 25 | 2.52 | -37.66 | -35.14 | -36.60 | -0.79 | 338 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 13.89 | -68.18 | -54.29 |
| Will 4 Jensen Huang affairs be reported by December 31? | 0.04 | -39.66 | -39.62 |
| Next Grok Model (4.8+) released by December 31, 2026? | 1.31 | -27.04 | -25.74 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| Will the U.S. invade Cuba in 2026? | 1.21 | -24.10 | -22.89 |
| US x Cuba effective ceasefire continues through December 31, 2026? | 5.77 | -26.05 | -20.28 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 10.71 | -26.78 | -16.07 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.16 | -17.39 | -12.23 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 12.39 | 0.09 | 12.48 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 10.15 | 9.87 | 20.02 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |
| Will OpenAI have the best AI model at the end of December 2026? | 3.64 | 22.64 | 26.28 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 19.52 | 8.45 | 27.97 |
| Miguel Díaz-Canel out as President of Cuba by December 31? | 11.86 | 16.96 | 28.82 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 20.30 | 14.38 | 34.68 |
| US x Iran effective ceasefire continues through December 31, 2026? | 5.55 | 35.43 | 40.98 |