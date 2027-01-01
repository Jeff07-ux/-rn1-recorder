# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 307 (264.9 h of data).
- **Reward:** $426.25 (pessimistic $156.96, optimistic $639.89).
- **Fill PnL** (marked to mid): $-453.14 on 1,302 fills, $29,481 traded.
- **Net:** $-26.89, pessimistic $-296.18. That is about $-2 per day (pessimistic $-27).
- **Hours with a positive net:** 180 of 307.

- **Open inventory now:** $865.17 across 51 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-81.95, pessimistic $-351.24. Inventory at liquidation $810.11 against $865.17 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.69% (pessimistic -29.62%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $48.52 (pessimistic $17.26, optimistic $72.42).
- **Fill PnL** (marked to mid): $-14.24 on 138 fills, $3,140 traded.
- **Net:** $34.27, pessimistic $3.01. That is about $39 per day (pessimistic $3).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/05 | 16 | 4 | 1.92 | -1.85 | 0.07 | -1.14 | -1.60 | 641 |
| 20261230/06 | 15 | 1 | 0.75 | -0.11 | 0.64 | 0.17 | +0.50 | 667 |
| 20261230/07 | 16 | 2 | 0.72 | 7.85 | 8.57 | 8.12 | +0.35 | 664 |
| 20261230/08 | 15 | 5 | 0.70 | -3.26 | -2.56 | -3.03 | -0.40 | 674 |
| 20261230/09 | 15 | 0 | 0.85 | -2.03 | -1.19 | -1.76 | +nan | 672 |
| 20261230/10 | 15 | 0 | 0.27 | -1.23 | -0.95 | -1.13 | +nan | 671 |
| 20261230/10 | 15 | 1 | 0.43 | 2.76 | 3.18 | 2.89 | +0.50 | 680 |
| 20261230/11 | 15 | 0 | 1.09 | -4.24 | -3.15 | -3.84 | +nan | 676 |
| 20261230/12 | 15 | 2 | 0.93 | 0.37 | 1.30 | 0.66 | +0.50 | 682 |
| 20261230/13 | 15 | 5 | 0.84 | 7.37 | 8.21 | 7.67 | -1.83 | 751 |
| 20261230/14 | 15 | 1 | 1.49 | -2.68 | -1.19 | -2.24 | +0.50 | 722 |
| 20261230/15 | 14 | 7 | 0.67 | 9.72 | 10.39 | 9.96 | -0.33 | 730 |
| 20261230/15 | 14 | 3 | 0.17 | -4.94 | -4.77 | -4.87 | +0.26 | 699 |
| 20261230/16 | 15 | 2 | 0.62 | -1.56 | -0.94 | -1.35 | -0.07 | 687 |
| 20261230/17 | 15 | 4 | 0.79 | -1.48 | -0.69 | -1.21 | +0.05 | 675 |
| 20261230/18 | 15 | 2 | 0.89 | -0.14 | 0.76 | 0.19 | -0.17 | 690 |
| 20261230/19 | 15 | 1 | 0.85 | 2.25 | 3.11 | 2.54 | +0.00 | 693 |
| 20261230/20 | 15 | 5 | 0.72 | 3.95 | 4.67 | 4.18 | -0.84 | 743 |
| 20261230/21 | 14 | 3 | 0.26 | 3.66 | 3.92 | 3.76 | -0.29 | 661 |
| 20261231/00 | 15 | 32 | 1.07 | -4.01 | -2.94 | -3.68 | +0.70 | 669 |
| 20261231/01 | 15 | 11 | 0.82 | 1.31 | 2.12 | 1.56 | -1.14 | 715 |
| 20261231/02 | 15 | 3 | 0.47 | 6.96 | 7.44 | 7.12 | -0.10 | 689 |
| 20261231/03 | 16 | 0 | 0.78 | 6.45 | 7.23 | 6.75 | +nan | 695 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 11.39 | -129.23 | -117.84 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.63 | -58.38 |
| US strike on Cuba by December 31? | 4.60 | -60.98 | -56.39 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.46 | -33.33 |
| Will the Houthis successfully target shipping by December 31, 2026? | 1.88 | -22.25 | -20.37 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 9.54 | -28.15 | -18.61 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.41 | -21.84 | -18.43 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.83 | -31.24 | -18.41 |
| Israel x Iran ceasefire continues through January 2, 2027? | 8.04 | 8.40 | 16.44 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 24.30 | -6.22 | 18.09 |
| Will 4 Jensen Huang affairs be reported by December 31? | 24.41 | -5.59 | 18.82 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.59 | 18.91 | 35.49 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.77 | 25.52 | 42.29 |
| Israel x Iran ceasefire continues through January 31, 2027? | 6.55 | 70.72 | 77.27 |