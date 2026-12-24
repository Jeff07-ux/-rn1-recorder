# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 120 (102.6 h of data).
- **Reward:** $188.73 (pessimistic $71.82, optimistic $291.13).
- **Fill PnL** (marked to mid): $-225.35 on 452 fills, $9,987 traded.
- **Net:** $-36.61, pessimistic $-153.53. That is about $-9 per day (pessimistic $-36).
- **Hours with a positive net:** 68 of 120.

- **Open inventory now:** $737.78 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-63.17, pessimistic $-180.09. Inventory at liquidation $711.22 against $737.78 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -3.66% (pessimistic -15.35%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.1 h of data).
- **Reward:** $35.68 (pessimistic $13.58, optimistic $55.72).
- **Fill PnL** (marked to mid): $-52.30 on 58 fills, $1,352 traded.
- **Net:** $-16.62, pessimistic $-38.72. That is about $-20 per day (pessimistic $-46).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/15 | 15 | 0 | 1.11 | 11.77 | 12.88 | 12.23 | +nan | 655 |
| 20261222/15 | 13 | 7 | 1.23 | -5.77 | -4.55 | -5.28 | -2.06 | 771 |
| 20261222/16 | 13 | 19 | 2.57 | 21.00 | 23.58 | 22.02 | +0.01 | 604 |
| 20261222/17 | 13 | 20 | 3.09 | 1.07 | 4.16 | 2.27 | -0.48 | 610 |
| 20261222/18 | 15 | 1 | 2.67 | -9.52 | -6.85 | -8.63 | +1.00 | 612 |
| 20261222/19 | 12 | 11 | 3.30 | -1.41 | 1.89 | -0.18 | -3.88 | 429 |
| 20261222/20 | 12 | 8 | 3.17 | 10.83 | 14.00 | 12.03 | +0.26 | 554 |
| 20261222/20 | 12 | 1 | 0.06 | 1.34 | 1.39 | 1.36 | +1.25 | 564 |
| 20261222/21 | 12 | 21 | 4.17 | 0.59 | 4.76 | 1.77 | -1.02 | 758 |
| 20261222/22 | 12 | 6 | 4.31 | -4.59 | -0.28 | -3.76 | -1.89 | 718 |
| 20261222/23 | 13 | 13 | 1.72 | 13.78 | 15.50 | 14.31 | -2.72 | 690 |
| 20261223/00 | 14 | 3 | 1.29 | -6.79 | -5.50 | -6.32 | +1.53 | 678 |
| 20261223/01 | 13 | 2 | 0.82 | 3.65 | 4.47 | 3.96 | +0.40 | 594 |
| 20261223/02 | 15 | 2 | 1.34 | -5.52 | -4.18 | -5.04 | -1.83 | 490 |
| 20261223/03 | 12 | 0 | 0.72 | 0.26 | 0.98 | 0.53 | +nan | 490 |
| 20261223/04 | 14 | 4 | 2.49 | -4.54 | -2.05 | -3.49 | -0.03 | 582 |
| 20261223/05 | 11 | 5 | 3.18 | -4.55 | -1.37 | -3.38 | -0.65 | 628 |
| 20261223/06 | 11 | 16 | 3.94 | -19.78 | -15.84 | -18.22 | -3.28 | 642 |
| 20261223/07 | 13 | 3 | 1.95 | 4.57 | 6.52 | 5.32 | +0.06 | 583 |
| 20261223/08 | 16 | 5 | 3.23 | 6.44 | 9.67 | 7.60 | +0.55 | 631 |
| 20261223/09 | 13 | 0 | 0.38 | 0.41 | 0.80 | 0.58 | +nan | 632 |
| 20261223/09 | 14 | 6 | 2.48 | 0.83 | 3.31 | 1.80 | +0.01 | 580 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.57 | -58.32 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.45 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 3.71 | -32.00 | -28.29 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.83 | -31.11 | -18.28 |
| Democratic 2028 presidential odds 66-68% on December 25? | 2.05 | -14.60 | -12.55 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.50 | -13.74 | -11.24 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 3.72 | -13.02 | -9.30 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.80 | -9.94 | -9.14 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.31 | 2.11 | 6.42 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 3.94 | 2.96 | 6.90 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 20.97 | -12.50 | 8.47 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 12.85 | 4.69 | 17.54 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Will 4 Jensen Huang affairs be reported by December 31? | 13.05 | 46.00 | 59.05 |