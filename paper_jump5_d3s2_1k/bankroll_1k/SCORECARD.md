# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 215 (184.6 h of data).
- **Reward:** $300.78 (pessimistic $113.11, optimistic $452.02).
- **Fill PnL** (marked to mid): $-460.90 on 912 fills, $19,774 traded.
- **Net:** $-160.12, pessimistic $-347.79. That is about $-21 per day (pessimistic $-45).
- **Hours with a positive net:** 126 of 215.

- **Open inventory now:** $589.00 across 40 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-211.62, pessimistic $-399.29. Inventory at liquidation $537.50 against $589.00 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -16.01% (pessimistic -34.78%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $45.66 (pessimistic $16.64, optimistic $60.55).
- **Fill PnL** (marked to mid): $11.04 on 226 fills, $4,692 traded.
- **Net:** $56.69, pessimistic $27.68. That is about $67 per day (pessimistic $33).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261227/11 | 19 | 19 | 1.13 | -0.17 | 0.95 | 0.20 | -0.53 | 401 |
| 20261227/12 | 18 | 19 | 1.71 | 5.77 | 7.48 | 6.36 | -0.16 | 470 |
| 20261227/13 | 19 | 8 | 1.72 | 4.22 | 5.94 | 4.80 | +1.11 | 466 |
| 20261227/14 | 20 | 19 | 3.07 | -2.70 | 0.36 | -1.64 | +0.30 | 529 |
| 20261227/15 | 18 | 17 | 2.94 | 17.88 | 20.82 | 19.11 | -0.27 | 459 |
| 20261227/15 | 19 | 11 | 2.25 | -8.48 | -6.23 | -7.63 | -0.55 | 474 |
| 20261227/16 | 21 | 18 | 6.86 | 2.49 | 9.34 | 5.36 | -1.45 | 465 |
| 20261227/17 | 22 | 6 | 2.81 | 2.44 | 5.25 | 3.32 | +0.12 | 421 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 11.39 | -129.23 | -117.84 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.59 | -58.35 |
| US strike on Cuba by December 31? | 4.60 | -60.98 | -56.39 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.46 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 7.60 | -37.50 | -29.90 |
| Will the Houthis successfully target shipping by December 31, 2026? | 1.88 | -22.25 | -20.37 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.41 | -21.84 | -18.43 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.83 | -31.24 | -18.41 |
| Israel x Iran ceasefire continues through January 31, 2027? | 0.87 | 10.77 | 11.64 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 22.78 | -5.65 | 17.13 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 9.42 | 13.51 | 22.94 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.59 | 18.91 | 35.49 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.25 | 50.31 | 70.56 |