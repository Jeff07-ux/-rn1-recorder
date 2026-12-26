# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 164 (140.6 h of data).
- **Reward:** $229.04 (pessimistic $86.72, optimistic $352.26).
- **Fill PnL** (marked to mid): $-420.44 on 558 fills, $12,435 traded.
- **Net:** $-191.40, pessimistic $-333.73. That is about $-33 per day (pessimistic $-57).
- **Hours with a positive net:** 92 of 164.

- **Open inventory now:** $767.17 across 30 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-216.80, pessimistic $-359.13. Inventory at liquidation $741.77 against $767.17 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -19.14% (pessimistic -33.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $24.53 (pessimistic $9.03, optimistic $36.89).
- **Fill PnL** (marked to mid): $-42.41 on 65 fills, $1,487 traded.
- **Net:** $-17.88, pessimistic $-33.37. That is about $-21 per day (pessimistic $-38).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/05 | 11 | 8 | 1.53 | -14.58 | -13.06 | -13.97 | -1.43 | 763 |
| 20261224/06 | 11 | 3 | 2.37 | 2.25 | 4.62 | 3.13 | +0.60 | 704 |
| 20261224/10 | 9 | 0 | 0.05 | 22.26 | 22.31 | 22.28 | +nan | 727 |
| 20261224/11 | 10 | 5 | 0.41 | 4.21 | 4.62 | 4.37 | -1.00 | 738 |
| 20261224/12 | 10 | 2 | 0.53 | -2.88 | -2.36 | -2.70 | +0.96 | 690 |
| 20261224/13 | 12 | 1 | 0.40 | 5.56 | 5.96 | 5.69 | -0.50 | 675 |
| 20261224/14 | 12 | 1 | 0.91 | 9.37 | 10.28 | 9.75 | -0.50 | 669 |
| 20261224/15 | 12 | 6 | 1.46 | -27.86 | -26.40 | -27.16 | -11.34 | 747 |
| 20261224/16 | 12 | 0 | 0.59 | 8.53 | 9.12 | 8.76 | +nan | 755 |
| 20261224/16 | 12 | 0 | 0.67 | -2.89 | -2.22 | -2.65 | +nan | 753 |
| 20261224/17 | 13 | 11 | 0.81 | -116.05 | -115.23 | -115.75 | -6.82 | 651 |
| 20261224/18 | 14 | 6 | 0.66 | 2.12 | 2.78 | 2.37 | +1.01 | 633 |
| 20261224/19 | 12 | 0 | 0.42 | 3.54 | 3.96 | 3.69 | +nan | 637 |
| 20261224/20 | 12 | 2 | 1.13 | 3.31 | 4.44 | 3.82 | +1.40 | 594 |
| 20261224/21 | 13 | 1 | 0.89 | -0.20 | 0.69 | 0.15 | -0.00 | 646 |
| 20261224/21 | 13 | 0 | 0.35 | 0.50 | 0.85 | 0.65 | +nan | 647 |
| 20261224/22 | 14 | 9 | 0.77 | -16.06 | -15.29 | -15.75 | -3.86 | 639 |
| 20261224/23 | 13 | 0 | 0.95 | -10.22 | -9.26 | -9.80 | +nan | 629 |
| 20261225/00 | 14 | 1 | 0.98 | 3.11 | 4.09 | 3.53 | -2.50 | 665 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 11.39 | -129.23 | -117.84 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.57 | -58.33 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.45 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 4.78 | -34.65 | -29.87 |
| Will the Houthis successfully target shipping by December 31, 2026? | 1.88 | -22.25 | -20.37 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.83 | -31.24 | -18.41 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.41 | -21.73 | -18.31 |
| Democratic 2028 presidential odds 66-68% on December 25? | 2.05 | -14.60 | -12.55 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.31 | 2.11 | 6.42 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 4.00 | 2.96 | 6.97 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 20.97 | -12.50 | 8.47 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 19.63 | -3.65 | 15.98 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Will 4 Jensen Huang affairs be reported by December 31? | 15.77 | 37.75 | 53.52 |