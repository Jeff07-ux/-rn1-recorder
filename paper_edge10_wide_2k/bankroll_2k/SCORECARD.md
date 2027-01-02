# Paper trading: rewards bot, bankroll $2,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $1,000, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 238 (233.5 h of data).
- **Reward:** $643.17 (pessimistic $200.84, optimistic $755.50).
- **Fill PnL** (marked to mid): $-335.24 on 1,418 fills, $31,520 traded.
- **Net:** $307.93, pessimistic $-134.39. That is about $32 per day (pessimistic $-14).
- **Hours with a positive net:** 160 of 238.

- **Open inventory now:** $679.39 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $301.16, pessimistic $-141.16. Inventory at liquidation $672.62 against $679.39 at mid.
- **Bankroll:** $2,000, fixed (profits not reinvested). Net since start = +15.40% (pessimistic -6.72%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (22.0 h of data).
- **Reward:** $59.26 (pessimistic $17.02, optimistic $66.75).
- **Fill PnL** (marked to mid): $-32.87 on 175 fills, $4,438 traded.
- **Net:** $26.38, pessimistic $-15.85. That is about $29 per day (pessimistic $-17).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/23 | 15 | 4 | 5.83 | -1.20 | 4.63 | 0.32 | +0.51 | 312 |
| 20270101/00 | 16 | 2 | 5.02 | -2.00 | 3.02 | -0.66 | -5.00 | 312 |
| 20270101/01 | 16 | 7 | 2.28 | -1.45 | 0.83 | -0.74 | -0.41 | 382 |
| 20270101/02 | 17 | 2 | 5.02 | 0.77 | 5.80 | 1.71 | +0.00 | 380 |
| 20270101/03 | 15 | 0 | 1.17 | -2.09 | -0.91 | -1.87 | +nan | 366 |
| 20270101/09 | 12 | 0 | 0.14 | 1.36 | 1.50 | 1.40 | +nan | 367 |
| 20270101/10 | 13 | 9 | 0.98 | -0.14 | 0.84 | 0.16 | -0.00 | 370 |
| 20270101/11 | 14 | 3 | 0.74 | -1.06 | -0.31 | -0.78 | +0.69 | 376 |
| 20270101/12 | 15 | 1 | 2.32 | 1.41 | 3.73 | 2.11 | +0.75 | 370 |
| 20270101/13 | 15 | 0 | 1.69 | 4.76 | 6.45 | 5.15 | +nan | 375 |
| 20270101/14 | 18 | 4 | 3.21 | 3.03 | 6.24 | 3.85 | +0.05 | 446 |
| 20270101/15 | 15 | 5 | 2.00 | 3.79 | 5.79 | 4.40 | +0.56 | 628 |
| 20270101/16 | 14 | 14 | 5.43 | -1.41 | 4.01 | 0.08 | -1.06 | 741 |
| 20270101/17 | 16 | 6 | 2.18 | -0.18 | 2.00 | 0.50 | -0.26 | 857 |
| 20270101/18 | 13 | 15 | 1.46 | 4.17 | 5.63 | 4.65 | +0.81 | 772 |
| 20270101/19 | 13 | 5 | 1.13 | -2.17 | -1.04 | -1.74 | +0.68 | 958 |
| 20270101/20 | 11 | 13 | 0.65 | 3.58 | 4.23 | 3.67 | -0.01 | 766 |
| 20270101/21 | 12 | 34 | 1.80 | -10.44 | -8.64 | -9.78 | -1.34 | 1,020 |
| 20270101/22 | 13 | 9 | 3.26 | -0.19 | 3.07 | 1.00 | -0.20 | 740 |
| 20270101/23 | 13 | 7 | 3.77 | -0.70 | 3.06 | -0.07 | -1.54 | 844 |
| 20270102/00 | 13 | 4 | 1.10 | -5.36 | -4.26 | -5.08 | +0.68 | 843 |
| 20270102/01 | 13 | 1 | 1.90 | 7.36 | 9.25 | 8.05 | -0.00 | 679 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Anthropic's valuation hit (HIGH) $2.25T by December 31? | 13.89 | -68.18 | -54.29 |
| Will 4 Jensen Huang affairs be reported by December 31? | 0.04 | -38.99 | -38.95 |
| Next Grok Model (4.8+) released by December 31, 2026? | 1.31 | -27.04 | -25.74 |
| Will Trump sign the chip export bill from December 29 to 31? | 0.82 | -24.86 | -24.03 |
| Will the U.S. invade Cuba in 2026? | 1.21 | -24.10 | -22.89 |
| US x Cuba effective ceasefire continues through December 31, 2026? | 5.77 | -26.05 | -20.28 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 10.71 | -26.78 | -16.07 |
| US x Iran effective ceasefire continues through December 25, 2026? | 5.16 | -17.39 | -12.23 |
| Cuba leader Miguel Diaz-Canel in US custody by December 31? | 10.15 | 9.87 | 20.02 |
| Will Paul vs. Doumbe end in a draw or No Contest? | 11.81 | 10.21 | 22.02 |
| Will OpenAI have the best AI model at the end of December 2026? | 3.64 | 22.64 | 26.28 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 19.52 | 8.45 | 27.97 |
| Miguel Díaz-Canel out as President of Cuba by December 31? | 11.86 | 16.96 | 28.82 |
| US x Cuba effective ceasefire continues through December 29, 2026? | 20.30 | 14.38 | 34.68 |
| Israel x Iran ceasefire continues through January 1, 2027? | 10.71 | 27.33 | 38.04 |
| US x Iran effective ceasefire continues through December 31, 2026? | 5.55 | 35.43 | 40.98 |