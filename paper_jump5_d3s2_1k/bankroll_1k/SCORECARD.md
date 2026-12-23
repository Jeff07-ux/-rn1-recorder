# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 101 (86.5 h of data).
- **Reward:** $160.36 (pessimistic $61.05, optimistic $246.74).
- **Fill PnL** (marked to mid): $-231.31 on 415 fills, $9,168 traded.
- **Net:** $-70.95, pessimistic $-170.26. That is about $-20 per day (pessimistic $-47).
- **Hours with a positive net:** 54 of 101.

- **Open inventory now:** $523.86 across 22 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-90.08, pessimistic $-189.39. Inventory at liquidation $504.73 against $523.86 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -7.09% (pessimistic -17.03%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $51.46 (pessimistic $18.20, optimistic $73.00).
- **Fill PnL** (marked to mid): $-86.64 on 136 fills, $3,356 traded.
- **Net:** $-35.18, pessimistic $-68.44. That is about $-42 per day (pessimistic $-82).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/20 | 12 | 13 | 1.57 | 2.01 | 3.58 | 2.64 | -1.22 | 395 |
| 20261221/23 | 14 | 3 | 1.74 | 16.63 | 18.37 | 17.26 | +0.12 | 424 |
| 20261222/00 | 12 | 3 | 1.48 | -8.15 | -6.66 | -7.63 | -0.93 | 438 |
| 20261222/01 | 11 | 7 | 2.53 | -7.01 | -4.48 | -5.99 | +0.65 | 461 |
| 20261222/02 | 14 | 4 | 1.34 | -20.24 | -18.90 | -19.73 | +0.35 | 516 |
| 20261222/03 | 12 | 6 | 1.84 | -7.12 | -5.27 | -6.33 | +1.02 | 499 |
| 20261222/04 | 11 | 1 | 0.78 | 5.14 | 5.92 | 5.44 | -2.50 | 475 |
| 20261222/04 | 10 | 3 | 0.47 | 13.53 | 14.00 | 13.72 | -0.63 | 438 |
| 20261222/05 | 12 | 6 | 1.40 | -4.34 | -2.94 | -3.81 | -1.22 | 477 |
| 20261222/06 | 11 | 8 | 1.46 | 2.77 | 4.23 | 3.34 | -0.40 | 491 |
| 20261222/07 | 12 | 6 | 2.14 | -1.54 | 0.60 | -0.79 | -1.96 | 418 |
| 20261222/08 | 11 | 9 | 3.11 | -8.55 | -5.43 | -7.41 | -1.99 | 544 |
| 20261222/09 | 12 | 1 | 1.96 | -0.58 | 1.38 | 0.13 | +0.50 | 530 |
| 20261222/10 | 12 | 3 | 0.56 | -2.02 | -1.46 | -1.79 | -0.12 | 656 |
| 20261222/10 | 11 | 6 | 2.99 | -4.50 | -1.51 | -3.29 | -0.53 | 764 |
| 20261222/11 | 9 | 6 | 1.86 | 0.22 | 2.08 | 0.90 | -2.07 | 611 |
| 20261222/12 | 11 | 4 | 2.58 | -23.17 | -20.58 | -22.25 | -4.22 | 739 |
| 20261222/13 | 11 | 5 | 1.94 | -10.29 | -8.35 | -9.59 | +1.28 | 664 |
| 20261222/14 | 14 | 9 | 1.06 | -0.67 | 0.40 | -0.28 | +0.81 | 643 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.56 | -58.31 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.45 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 3.71 | -32.00 | -28.29 |
| Democratic 2028 presidential odds 66-68% on December 25? | 1.09 | -14.60 | -13.51 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.50 | -13.74 | -11.24 |
| Anthropic announces its own chip before 2028? | 6.12 | -16.50 | -10.38 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 3.72 | -13.02 | -9.30 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.80 | -9.94 | -9.14 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.31 | 2.11 | 6.42 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 3.73 | 2.96 | 6.70 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 20.97 | -12.50 | 8.47 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 10.69 | 3.81 | 14.50 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Will 4 Jensen Huang affairs be reported by December 31? | 10.46 | 18.41 | 28.88 |