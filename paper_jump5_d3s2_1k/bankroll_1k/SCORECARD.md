# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 196 (168.4 h of data).
- **Reward:** $257.71 (pessimistic $97.40, optimistic $395.34).
- **Fill PnL** (marked to mid): $-454.30 on 695 fills, $15,315 traded.
- **Net:** $-196.59, pessimistic $-356.91. That is about $-28 per day (pessimistic $-51).
- **Hours with a positive net:** 113 of 196.

- **Open inventory now:** $419.06 across 33 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-218.16, pessimistic $-378.48. Inventory at liquidation $397.49 against $419.06 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -19.66% (pessimistic -35.69%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 18 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $14.54 (pessimistic $5.32, optimistic $21.01).
- **Fill PnL** (marked to mid): $-34.24 on 83 fills, $1,667 traded.
- **Net:** $-19.69, pessimistic $-28.92. That is about $-23 per day (pessimistic $-34).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261227/00 | 15 | 1 | 0.26 | 5.65 | 5.91 | 5.76 | +1.50 | 674 |
| 20261227/01 | 15 | 0 | 0.29 | 1.26 | 1.55 | 1.36 | +nan | 675 |
| 20261227/02 | 16 | 0 | 0.33 | -2.21 | -1.88 | -2.09 | +nan | 673 |
| 20261227/03 | 16 | 4 | 1.10 | -17.78 | -16.68 | -17.37 | -1.94 | 701 |
| 20261227/04 | 15 | 5 | 0.49 | -6.51 | -6.03 | -6.34 | -0.50 | 673 |
| 20261227/04 | 15 | 0 | 0.34 | 2.82 | 3.16 | 2.92 | +nan | 676 |
| 20261227/05 | 16 | 5 | 0.42 | 13.22 | 13.64 | 13.37 | -0.48 | 530 |
| 20261227/06 | 18 | 1 | 0.65 | 2.50 | 3.15 | 2.73 | -6.00 | 528 |
| 20261227/07 | 18 | 0 | 0.47 | 0.53 | 1.00 | 0.70 | +nan | 528 |
| 20261227/08 | 18 | 1 | 0.57 | 12.77 | 13.33 | 12.96 | +0.50 | 559 |
| 20261227/09 | 17 | 2 | 0.82 | -6.93 | -6.12 | -6.64 | -0.60 | 529 |
| 20261227/09 | 16 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 529 |
| 20261227/10 | 18 | 6 | 0.71 | 11.27 | 11.98 | 11.53 | -4.78 | 419 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 11.39 | -129.23 | -117.84 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.61 | -58.37 |
| US strike on Cuba by December 31? | 4.60 | -60.98 | -56.39 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.46 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 6.18 | -37.45 | -31.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 1.88 | -22.25 | -20.37 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.41 | -21.84 | -18.43 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.83 | -31.24 | -18.41 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 21.01 | -12.28 | 8.74 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 6.18 | 5.07 | 11.25 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 21.58 | -7.65 | 13.93 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 4.33 | 12.03 | 16.36 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Will 4 Jensen Huang affairs be reported by December 31? | 18.87 | 57.49 | 76.35 |