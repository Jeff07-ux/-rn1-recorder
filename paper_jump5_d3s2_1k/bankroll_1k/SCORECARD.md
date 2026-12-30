# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 252 (216.9 h of data).
- **Reward:** $352.54 (pessimistic $131.00, optimistic $529.38).
- **Fill PnL** (marked to mid): $-459.36 on 1,055 fills, $23,494 traded.
- **Net:** $-106.82, pessimistic $-328.36. That is about $-12 per day (pessimistic $-36).
- **Hours with a positive net:** 148 of 252.

- **Open inventory now:** $768.35 across 45 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-160.18, pessimistic $-381.72. Inventory at liquidation $714.99 against $768.35 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -10.68% (pessimistic -32.84%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $28.37 (pessimistic $10.17, optimistic $43.70).
- **Fill PnL** (marked to mid): $-26.32 on 66 fills, $1,854 traded.
- **Net:** $2.05, pessimistic $-16.14. That is about $2 per day (pessimistic $-18).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/18 | 21 | 20 | 2.62 | -16.25 | -13.63 | -15.32 | -0.97 | 437 |
| 20261227/19 | 19 | 6 | 2.18 | -20.16 | -17.98 | -19.28 | -4.27 | 455 |
| 20261227/20 | 19 | 1 | 1.67 | -3.48 | -1.80 | -2.91 | -1.70 | 456 |
| 20261227/20 | 17 | 1 | 0.15 | -0.11 | 0.04 | -0.05 | +0.50 | 483 |
| 20261227/21 | 21 | 6 | 2.13 | 9.40 | 11.53 | 10.22 | +1.11 | 482 |
| 20261227/22 | 19 | 5 | 1.35 | -1.31 | 0.04 | -0.94 | -1.08 | 533 |
| 20261227/23 | 17 | 16 | 1.67 | 11.79 | 13.46 | 12.46 | -0.50 | 465 |
| 20261228/00 | 18 | 15 | 1.97 | -6.44 | -4.46 | -5.78 | -0.22 | 459 |
| 20261228/01 | 17 | 3 | 1.42 | 3.31 | 4.72 | 3.87 | +1.11 | 529 |
| 20261228/02 | 17 | 2 | 0.42 | -3.61 | -3.18 | -3.44 | -1.50 | 514 |
| 20261228/08 | 16 | 25 | 4.99 | -1.18 | 3.81 | 0.42 | -1.45 | 589 |
| 20261228/09 | 17 | 14 | 4.04 | 0.56 | 4.59 | 1.96 | +0.14 | 627 |
| 20261228/10 | 18 | 10 | 3.10 | 8.80 | 11.90 | 9.84 | +0.44 | 713 |
| 20261228/11 | 19 | 7 | 6.14 | 4.96 | 11.10 | 6.83 | +0.09 | 719 |
| 20261228/12 | 16 | 9 | 3.52 | 0.16 | 3.68 | 1.50 | -0.24 | 711 |
| 20261228/13 | 17 | 9 | 1.18 | 1.38 | 2.56 | 1.51 | -1.21 | 814 |
| 20261228/13 | 16 | 4 | 0.16 | 17.56 | 17.71 | 17.62 | -4.34 | 753 |
| 20261228/14 | 18 | 15 | 0.98 | -0.03 | 0.95 | 0.35 | -3.95 | 727 |
| 20261228/15 | 17 | 3 | 0.64 | -3.32 | -2.69 | -3.10 | +0.75 | 767 |
| 20261228/16 | 19 | 1 | 1.27 | -0.73 | 0.55 | -0.18 | +1.50 | 759 |
| 20261228/17 | 18 | 1 | 0.84 | 0.74 | 1.58 | 0.96 | -3.00 | 691 |
| 20261228/18 | 20 | 3 | 0.45 | -1.48 | -1.03 | -1.32 | -0.01 | 729 |
| 20261228/19 | 18 | 1 | 0.24 | 7.19 | 7.43 | 7.29 | -2.50 | 729 |
| 20261228/19 | 18 | 0 | 0.84 | -7.93 | -7.09 | -7.67 | +nan | 721 |
| 20261228/20 | 17 | 1 | 0.71 | -3.02 | -2.30 | -2.75 | -0.50 | 791 |
| 20261228/21 | 16 | 2 | 0.52 | 2.44 | 2.95 | 2.63 | +1.00 | 708 |
| 20261228/22 | 16 | 1 | 1.04 | -3.50 | -2.46 | -3.11 | -0.25 | 666 |
| 20261228/23 | 17 | 0 | 0.67 | 3.83 | 4.50 | 4.06 | +nan | 669 |
| 20261229/00 | 16 | 4 | 1.11 | -0.18 | 0.93 | 0.20 | +0.37 | 752 |
| 20261229/00 | 16 | 1 | 0.48 | 1.18 | 1.66 | 1.37 | -0.00 | 744 |
| 20261229/01 | 15 | 2 | 0.51 | -1.36 | -0.85 | -1.19 | -4.35 | 784 |
| 20261229/02 | 16 | 2 | 0.36 | -5.41 | -5.05 | -5.28 | +1.33 | 767 |
| 20261229/03 | 16 | 0 | 0.72 | -0.05 | 0.67 | 0.19 | +nan | 767 |
| 20261229/04 | 16 | 14 | 3.71 | 5.64 | 9.35 | 6.91 | +0.22 | 731 |
| 20261229/05 | 15 | 5 | 4.72 | -5.36 | -0.64 | -3.58 | -0.17 | 814 |
| 20261229/05 | 15 | 0 | 0.14 | 0.13 | 0.27 | 0.19 | +nan | 814 |
| 20261229/06 | 15 | 2 | 0.71 | 0.91 | 1.62 | 1.15 | +0.35 | 813 |
| 20261229/07 | 15 | 4 | 0.57 | 2.38 | 2.95 | 2.55 | +0.90 | 775 |
| 20261229/08 | 15 | 1 | 3.82 | -3.62 | 0.20 | -2.23 | -1.50 | 789 |
| 20261229/09 | 17 | 1 | 0.70 | -7.22 | -6.52 | -6.98 | +1.00 | 735 |
| 20261229/10 | 17 | 0 | 1.87 | -6.46 | -4.59 | -5.85 | +nan | 729 |
| 20261229/11 | 18 | 2 | 0.42 | -3.13 | -2.71 | -3.00 | -2.94 | 726 |
| 20261229/18 | 14 | 5 | 0.81 | 0.26 | 1.07 | 0.55 | +0.34 | 728 |
| 20261229/19 | 14 | 2 | 0.76 | -7.62 | -6.86 | -7.37 | -0.06 | 657 |
| 20261229/20 | 17 | 7 | 1.03 | 13.88 | 14.91 | 14.25 | -0.78 | 652 |
| 20261229/21 | 18 | 3 | 1.00 | -2.73 | -1.74 | -2.35 | -0.31 | 650 |
| 20261229/22 | 16 | 0 | 1.46 | -2.03 | -0.56 | -1.45 | +nan | 648 |
| 20261229/23 | 16 | 7 | 0.52 | -5.26 | -4.74 | -5.07 | -1.96 | 768 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 11.39 | -129.23 | -117.84 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.63 | -58.38 |
| US strike on Cuba by December 31? | 4.60 | -60.98 | -56.39 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.46 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 8.01 | -40.80 | -32.79 |
| Will the Houthis successfully target shipping by December 31, 2026? | 1.88 | -22.25 | -20.37 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.41 | -21.84 | -18.43 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.83 | -31.24 | -18.41 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 23.30 | -6.34 | 16.96 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Israel x Iran ceasefire continues through January 31, 2027? | 1.69 | 26.43 | 28.12 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.59 | 18.91 | 35.49 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 16.07 | 20.15 | 36.21 |
| Will 4 Jensen Huang affairs be reported by December 31? | 22.62 | 47.49 | 70.10 |