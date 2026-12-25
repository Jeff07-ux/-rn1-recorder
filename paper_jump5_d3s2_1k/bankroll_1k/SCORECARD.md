# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 142 (121.8 h of data).
- **Reward:** $207.70 (pessimistic $78.86, optimistic $320.24).
- **Fill PnL** (marked to mid): $-397.53 on 500 fills, $11,018 traded.
- **Net:** $-189.83, pessimistic $-318.67. That is about $-37 per day (pessimistic $-63).
- **Hours with a positive net:** 80 of 142.

- **Open inventory now:** $694.68 across 28 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-215.43, pessimistic $-344.27. Inventory at liquidation $669.08 against $694.68 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -18.98% (pessimistic -31.87%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $19.42 (pessimistic $7.22, optimistic $29.90).
- **Fill PnL** (marked to mid): $-145.71 on 53 fills, $1,139 traded.
- **Net:** $-126.29, pessimistic $-138.49. That is about $-150 per day (pessimistic $-164).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/10 | 14 | 4 | 2.39 | -12.90 | -10.50 | -11.96 | -4.52 | 658 |
| 20261223/11 | 13 | 5 | 3.22 | -11.01 | -7.79 | -9.89 | +0.05 | 648 |
| 20261223/12 | 14 | 3 | 1.60 | -1.53 | 0.07 | -0.95 | -2.27 | 662 |
| 20261223/13 | 14 | 1 | 2.32 | -31.77 | -29.45 | -30.88 | +0.50 | 657 |
| 20261223/14 | 14 | 4 | 1.47 | -16.46 | -14.99 | -15.93 | -1.30 | 685 |
| 20261223/14 | 13 | 9 | 0.84 | -5.73 | -4.90 | -5.42 | +0.22 | 558 |
| 20261223/15 | 14 | 4 | 1.08 | -2.76 | -1.68 | -2.28 | +1.58 | 524 |
| 20261223/16 | 12 | 0 | 0.88 | 0.64 | 1.53 | 0.97 | +nan | 524 |
| 20261223/17 | 12 | 1 | 2.55 | 3.11 | 5.65 | 4.01 | -4.00 | 488 |
| 20261223/18 | 14 | 0 | 2.10 | 0.43 | 2.53 | 1.22 | +nan | 488 |
| 20261223/19 | 13 | 1 | 0.89 | -4.75 | -3.86 | -4.46 | -7.50 | 496 |
| 20261223/19 | 13 | 0 | 0.07 | 0.00 | 0.07 | 0.03 | +nan | 496 |
| 20261223/20 | 14 | 2 | 1.61 | 0.03 | 1.65 | 0.63 | -0.95 | 553 |
| 20261223/21 | 15 | 0 | 1.86 | 0.43 | 2.29 | 1.15 | +nan | 553 |
| 20261223/22 | 15 | 3 | 1.86 | 7.30 | 9.16 | 8.00 | -0.34 | 523 |
| 20261223/23 | 14 | 0 | 2.43 | 1.35 | 3.77 | 2.37 | +nan | 524 |
| 20261224/00 | 14 | 0 | 1.60 | -4.70 | -3.10 | -4.15 | +nan | 519 |
| 20261224/01 | 12 | 1 | 0.83 | -2.04 | -1.22 | -1.73 | +0.50 | 550 |
| 20261224/01 | 13 | 3 | 1.23 | 0.39 | 1.62 | 0.87 | +0.15 | 603 |
| 20261224/02 | 12 | 5 | 2.10 | 2.62 | 4.72 | 3.46 | -1.96 | 648 |
| 20261224/03 | 12 | 1 | 2.24 | -1.45 | 0.79 | -0.58 | +0.50 | 670 |
| 20261224/04 | 11 | 4 | 1.77 | -11.54 | -9.77 | -10.86 | -0.23 | 747 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 11.39 | -129.23 | -117.84 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.48 | -58.24 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.45 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 4.04 | -33.80 | -29.76 |
| Will the Houthis successfully target shipping by December 31, 2026? | 1.88 | -22.25 | -20.37 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.83 | -31.24 | -18.41 |
| Democratic 2028 presidential odds 66-68% on December 25? | 2.05 | -14.60 | -12.55 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.50 | -13.74 | -11.24 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.31 | 2.11 | 6.42 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 3.94 | 2.96 | 6.90 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 16.35 | -8.58 | 7.77 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 20.97 | -12.50 | 8.47 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Will 4 Jensen Huang affairs be reported by December 31? | 14.81 | 51.96 | 66.77 |