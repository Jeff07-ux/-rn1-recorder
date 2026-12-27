# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 183 (157.3 h of data).
- **Reward:** $251.23 (pessimistic $95.06, optimistic $385.80).
- **Fill PnL** (marked to mid): $-470.88 on 670 fills, $14,775 traded.
- **Net:** $-219.65, pessimistic $-375.82. That is about $-34 per day (pessimistic $-57).
- **Hours with a positive net:** 104 of 183.

- **Open inventory now:** $706.45 across 33 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-243.34, pessimistic $-399.51. Inventory at liquidation $682.76 against $706.45 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -21.96% (pessimistic -37.58%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $28.30 (pessimistic $10.71, optimistic $42.89).
- **Fill PnL** (marked to mid): $-91.83 on 126 fills, $2,610 traded.
- **Net:** $-63.53, pessimistic $-81.12. That is about $-74 per day (pessimistic $-94).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/01 | 13 | 0 | 0.55 | -10.36 | -9.81 | -10.17 | +nan | 655 |
| 20261225/02 | 15 | 1 | 1.11 | 0.71 | 1.82 | 1.15 | -6.00 | 646 |
| 20261225/03 | 14 | 0 | 0.38 | -1.73 | -1.35 | -1.58 | +nan | 644 |
| 20261225/03 | 14 | 0 | 1.64 | -0.93 | 0.72 | -0.77 | +nan | 643 |
| 20261225/04 | 12 | 0 | 0.59 | -0.27 | 0.32 | -0.07 | +nan | 643 |
| 20261225/05 | 14 | 5 | 1.39 | -8.22 | -6.83 | -7.77 | -1.50 | 689 |
| 20261225/06 | 15 | 2 | 1.79 | -11.27 | -9.49 | -10.55 | -5.50 | 695 |
| 20261225/07 | 16 | 3 | 1.33 | 3.23 | 4.55 | 3.70 | -2.24 | 722 |
| 20261225/08 | 11 | 1 | 0.22 | 7.24 | 7.46 | 7.32 | +1.00 | 705 |
| 20261225/08 | 11 | 1 | 0.19 | 1.81 | 1.99 | 1.88 | +1.00 | 701 |
| 20261225/09 | 11 | 1 | 1.08 | -4.10 | -3.02 | -3.69 | -0.50 | 739 |
| 20261225/10 | 13 | 4 | 1.00 | -5.30 | -4.30 | -4.93 | -2.75 | 757 |
| 20261225/11 | 13 | 1 | 1.56 | 2.50 | 4.06 | 3.06 | -2.00 | 751 |
| 20261225/12 | 14 | 5 | 1.11 | 2.86 | 3.96 | 3.28 | -4.23 | 703 |
| 20261225/13 | 13 | 2 | 1.03 | 6.52 | 7.55 | 6.91 | -1.00 | 669 |
| 20261225/17 | 12 | 0 | 0.43 | -6.95 | -6.52 | -6.80 | +nan | 662 |
| 20261225/18 | 13 | 0 | 1.58 | -3.44 | -1.86 | -2.93 | +nan | 659 |
| 20261225/19 | 13 | 3 | 0.95 | 2.71 | 3.66 | 3.07 | -0.50 | 658 |
| 20261225/20 | 13 | 1 | 1.24 | -2.41 | -1.17 | -1.98 | +2.00 | 628 |
| 20261225/21 | 13 | 2 | 0.80 | 3.37 | 4.17 | 3.67 | +0.00 | 618 |
| 20261225/22 | 12 | 5 | 0.72 | 1.51 | 2.23 | 1.80 | +0.35 | 628 |
| 20261225/22 | 12 | 0 | 0.07 | -0.01 | 0.06 | 0.01 | +nan | 628 |
| 20261225/23 | 12 | 9 | 1.47 | 5.91 | 7.38 | 6.42 | +0.63 | 663 |
| 20261226/00 | 13 | 6 | 0.46 | 3.03 | 3.49 | 3.18 | -2.79 | 653 |
| 20261226/01 | 16 | 7 | 1.29 | -2.77 | -1.48 | -2.32 | -0.05 | 722 |
| 20261226/02 | 14 | 4 | 1.27 | -18.15 | -16.88 | -17.69 | -0.92 | 713 |
| 20261226/03 | 14 | 1 | 1.79 | -2.15 | -0.36 | -1.36 | -1.50 | 762 |
| 20261226/04 | 15 | 0 | 0.52 | -1.80 | -1.28 | -1.63 | +nan | 760 |
| 20261226/04 | 14 | 2 | 1.23 | -16.53 | -15.29 | -16.04 | -4.00 | 767 |
| 20261226/05 | 15 | 10 | 2.52 | 6.66 | 9.18 | 7.68 | -0.28 | 645 |
| 20261226/06 | 15 | 8 | 1.97 | -5.20 | -3.23 | -4.45 | -0.13 | 595 |
| 20261226/07 | 15 | 19 | 2.65 | 6.82 | 9.47 | 7.83 | -0.85 | 622 |
| 20261226/08 | 14 | 3 | 2.15 | -11.27 | -9.11 | -10.41 | -3.50 | 663 |
| 20261226/09 | 13 | 7 | 2.67 | 11.20 | 13.88 | 12.17 | -0.11 | 626 |
| 20261226/09 | 13 | 3 | 0.36 | 5.72 | 6.08 | 5.84 | +1.21 | 798 |
| 20261226/10 | 14 | 2 | 0.87 | -2.46 | -1.59 | -2.14 | -2.50 | 813 |
| 20261226/11 | 14 | 2 | 0.93 | -11.11 | -10.18 | -10.79 | -1.56 | 963 |
| 20261226/12 | 13 | 1 | 0.78 | -93.25 | -92.47 | -92.96 | +0.75 | 852 |
| 20261226/13 | 13 | 13 | 1.59 | 31.39 | 32.98 | 32.01 | -3.29 | 525 |
| 20261226/14 | 15 | 8 | 1.57 | -6.78 | -5.22 | -6.23 | -1.81 | 553 |
| 20261226/15 | 15 | 0 | 0.07 | 0.00 | 0.07 | 0.02 | +nan | 553 |
| 20261226/15 | 16 | 2 | 1.00 | -0.97 | 0.03 | -0.59 | +1.05 | 600 |
| 20261226/16 | 15 | 5 | 0.47 | 2.76 | 3.23 | 2.93 | -8.09 | 640 |
| 20261226/17 | 14 | 4 | 0.47 | 4.93 | 5.40 | 5.10 | -0.27 | 678 |
| 20261226/18 | 14 | 9 | 0.46 | 2.58 | 3.04 | 2.73 | -0.22 | 721 |
| 20261226/19 | 14 | 11 | 0.52 | 8.49 | 9.00 | 8.68 | +0.76 | 581 |
| 20261226/20 | 16 | 4 | 0.53 | -1.87 | -1.34 | -1.65 | -0.11 | 629 |
| 20261226/23 | 16 | 1 | 0.61 | 1.91 | 2.53 | 2.13 | -0.00 | 706 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 11.39 | -129.23 | -117.84 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.54 | -58.29 |
| US strike on Cuba by December 31? | 4.60 | -60.98 | -56.39 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.45 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.80 | -37.10 | -31.30 |
| Will the Houthis successfully target shipping by December 31, 2026? | 1.88 | -22.25 | -20.37 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.41 | -21.90 | -18.49 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.83 | -31.24 | -18.41 |
| Will no Fed rate cuts happen in 2027? | 3.63 | 3.96 | 7.59 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 3.80 | 4.28 | 8.08 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 20.97 | -12.50 | 8.47 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 21.32 | -7.65 | 13.67 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Will 4 Jensen Huang affairs be reported by December 31? | 17.91 | 52.36 | 70.27 |