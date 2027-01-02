# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 330 (283.7 h of data).
- **Reward:** $494.42 (pessimistic $180.04, optimistic $738.18).
- **Fill PnL** (marked to mid): $-450.39 on 1,770 fills, $42,204 traded.
- **Net:** $44.03, pessimistic $-270.35. That is about $4 per day (pessimistic $-23).
- **Hours with a positive net:** 198 of 330.

- **Open inventory now:** $819.41 across 54 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-7.48, pessimistic $-321.86. Inventory at liquidation $767.90 against $819.41 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +4.40% (pessimistic -27.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.8 h of data).
- **Reward:** $72.03 (pessimistic $24.38, optimistic $103.96).
- **Fill PnL** (marked to mid): $16.08 on 477 fills, $12,885 traded.
- **Net:** $88.10, pessimistic $40.46. That is about $107 per day (pessimistic $49).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261231/04 | 16 | 1 | 0.36 | 2.37 | 2.73 | 2.49 | +1.50 | 753 |
| 20261231/05 | 15 | 1 | 0.42 | -4.11 | -3.69 | -3.94 | -3.50 | 808 |
| 20261231/05 | 14 | 0 | 0.20 | 0.85 | 1.05 | 0.93 | +nan | 809 |
| 20261231/06 | 13 | 3 | 2.07 | 1.75 | 3.81 | 2.67 | -2.07 | 765 |
| 20261231/07 | 15 | 5 | 2.45 | -4.54 | -2.09 | -3.57 | -0.25 | 761 |
| 20261231/08 | 14 | 5 | 1.62 | 9.25 | 10.87 | 9.79 | +0.72 | 842 |
| 20261231/09 | 14 | 1 | 0.92 | -4.19 | -3.28 | -3.91 | -3.00 | 806 |
| 20261231/10 | 13 | 2 | 1.58 | -2.12 | -0.55 | -1.53 | -0.72 | 843 |
| 20261231/11 | 14 | 2 | 1.86 | -6.90 | -5.04 | -6.24 | -2.31 | 816 |
| 20261231/12 | 13 | 3 | 1.36 | 2.87 | 4.23 | 3.41 | +1.29 | 855 |
| 20261231/13 | 14 | 8 | 1.26 | 14.86 | 16.12 | 15.25 | -0.80 | 827 |
| 20261231/14 | 13 | 2 | 0.71 | -5.46 | -4.74 | -5.23 | -3.70 | 791 |
| 20261231/15 | 14 | 1 | 1.34 | -2.23 | -0.88 | -1.72 | +1.00 | 785 |
| 20261231/16 | 14 | 0 | 0.29 | 3.13 | 3.42 | 3.23 | +nan | 788 |
| 20261231/16 | 14 | 0 | 0.31 | 0.15 | 0.46 | 0.26 | +nan | 789 |
| 20261231/17 | 13 | 3 | 0.38 | 0.95 | 1.33 | 1.08 | +0.72 | 827 |
| 20261231/18 | 13 | 6 | 0.61 | 6.83 | 7.44 | 7.05 | -1.17 | 798 |
| 20261231/19 | 13 | 11 | 0.92 | -3.47 | -2.55 | -3.17 | -0.22 | 809 |
| 20261231/20 | 13 | 7 | 2.54 | -23.40 | -20.86 | -22.50 | -0.25 | 741 |
| 20261231/21 | 13 | 9 | 3.17 | 0.28 | 3.45 | 1.27 | +0.25 | 785 |
| 20261231/21 | 14 | 1 | 0.19 | -3.31 | -3.12 | -3.25 | +2.00 | 778 |
| 20261231/22 | 14 | 13 | 3.95 | -9.69 | -5.74 | -8.36 | -0.18 | 742 |
| 20261231/23 | 13 | 30 | 7.60 | 2.78 | 10.38 | 5.40 | +1.28 | 793 |
| 20270101/00 | 14 | 16 | 8.91 | -1.82 | 7.09 | 1.49 | +0.70 | 810 |
| 20270101/01 | 15 | 9 | 3.85 | 13.33 | 17.18 | 14.63 | -1.32 | 865 |
| 20270101/02 | 15 | 5 | 4.12 | 1.25 | 5.38 | 2.56 | -1.99 | 830 |
| 20270101/03 | 15 | 0 | 0.65 | 3.75 | 4.40 | 3.96 | +nan | 834 |
| 20270101/09 | 13 | 3 | 0.41 | 1.25 | 1.66 | 1.37 | -1.06 | 900 |
| 20270101/10 | 13 | 11 | 2.81 | -1.66 | 1.15 | -0.79 | -0.03 | 896 |
| 20270101/11 | 13 | 5 | 1.72 | 2.31 | 4.02 | 2.87 | -0.10 | 921 |
| 20270101/12 | 13 | 6 | 1.62 | 3.08 | 4.69 | 3.61 | +0.76 | 807 |
| 20270101/13 | 14 | 6 | 1.63 | -6.43 | -4.81 | -5.90 | -0.90 | 816 |
| 20270101/14 | 14 | 7 | 4.08 | 12.31 | 16.39 | 13.65 | +0.65 | 774 |
| 20270101/15 | 15 | 7 | 2.81 | 3.54 | 6.35 | 4.51 | +0.18 | 880 |
| 20270101/15 | 14 | 6 | 2.95 | 2.53 | 5.48 | 3.56 | -0.44 | 839 |
| 20270101/16 | 13 | 19 | 4.56 | -0.10 | 4.45 | 1.47 | -0.34 | 787 |
| 20270101/17 | 14 | 19 | 5.56 | 14.79 | 20.35 | 16.79 | +0.76 | 781 |
| 20270101/18 | 14 | 35 | 4.78 | 7.53 | 12.31 | 9.23 | +0.02 | 728 |
| 20270101/19 | 14 | 26 | 4.33 | 5.79 | 10.12 | 7.33 | -0.37 | 835 |
| 20270101/20 | 14 | 37 | 3.95 | 12.90 | 16.85 | 14.24 | +0.23 | 856 |
| 20270101/20 | 14 | 46 | 2.25 | 7.34 | 9.59 | 8.19 | +0.16 | 723 |
| 20270101/21 | 15 | 60 | 5.94 | 23.87 | 29.81 | 25.92 | +0.22 | 811 |
| 20270101/22 | 13 | 147 | 7.09 | -75.80 | -68.70 | -73.74 | -0.59 | 782 |
| 20270101/23 | 11 | 6 | 3.12 | -19.28 | -16.16 | -18.21 | -1.70 | 827 |
| 20270102/00 | 11 | 9 | 1.12 | 7.31 | 8.43 | 7.73 | -0.21 | 836 |
| 20270102/01 | 11 | 4 | 1.33 | -5.01 | -3.68 | -4.55 | -1.30 | 782 |
| 20270102/02 | 10 | 2 | 0.29 | 2.61 | 2.90 | 2.73 | +0.50 | 803 |
| 20270102/02 | 11 | 2 | 1.05 | -1.12 | -0.06 | -0.71 | +0.50 | 819 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 11.39 | -129.23 | -117.84 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.63 | -58.38 |
| US strike on Cuba by December 31? | 4.60 | -60.98 | -56.39 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.46 | -33.33 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 5.41 | -31.86 | -26.45 |
| Will the Houthis successfully target shipping by December 31, 2026? | 1.88 | -22.25 | -20.37 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 9.54 | -28.15 | -18.61 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.41 | -21.84 | -18.43 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 24.30 | -6.22 | 18.09 |
| Will 4 Jensen Huang affairs be reported by December 31? | 24.42 | -6.25 | 18.18 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.59 | 18.91 | 35.49 |
| Israel x Iran ceasefire continues through January 1, 2027? | 19.43 | 16.52 | 35.95 |
| US x Iran effective ceasefire continues through January 2, 2027? | 17.63 | 20.62 | 38.24 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.77 | 25.52 | 42.29 |
| Israel x Iran ceasefire continues through January 31, 2027? | 13.51 | 96.59 | 110.11 |