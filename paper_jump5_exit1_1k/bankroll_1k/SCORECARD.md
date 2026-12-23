# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 95 (81.5 h of data).
- **Reward:** $356.10 (pessimistic $164.17, optimistic $489.38).
- **Fill PnL** (marked to mid): $-384.98 on 718 fills, $12,188 traded.
- **Net:** $-28.88, pessimistic $-220.81. That is about $-9 per day (pessimistic $-65).
- **Hours with a positive net:** 50 of 95.

- **Open inventory now:** $721.40 across 34 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-66.55, pessimistic $-258.48. Inventory at liquidation $683.73 against $721.40 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -2.89% (pessimistic -22.08%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $80.77 (pessimistic $38.36, optimistic $112.94).
- **Fill PnL** (marked to mid): $-99.10 on 152 fills, $2,696 traded.
- **Net:** $-18.33, pessimistic $-60.74. That is about $-22 per day (pessimistic $-73).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/10 | 6 | 2 | 2.36 | -2.08 | 0.29 | -0.99 | +0.00 | 586 |
| 20261221/11 | 8 | 3 | 2.08 | 0.95 | 3.02 | 1.87 | -3.90 | 566 |
| 20261221/12 | 7 | 0 | 2.41 | -4.77 | -2.37 | -3.71 | +nan | 562 |
| 20261221/13 | 5 | 5 | 1.80 | -5.82 | -4.02 | -5.07 | -0.93 | 615 |
| 20261221/14 | 7 | 8 | 3.52 | -7.86 | -4.35 | -6.49 | -2.10 | 610 |
| 20261221/15 | 7 | 2 | 2.47 | -1.47 | 1.00 | -0.55 | -9.32 | 628 |
| 20261221/15 | 8 | 2 | 1.39 | 1.25 | 2.64 | 1.77 | -0.15 | 599 |
| 20261221/16 | 10 | 15 | 4.01 | -0.93 | 3.09 | 0.71 | -2.47 | 599 |
| 20261221/17 | 11 | 0 | 2.71 | 0.84 | 3.55 | 1.97 | +nan | 600 |
| 20261221/18 | 10 | 2 | 2.15 | -34.95 | -32.80 | -34.12 | +0.44 | 660 |
| 20261221/19 | 13 | 22 | 4.36 | -1.56 | 2.80 | 0.33 | -2.13 | 551 |
| 20261221/20 | 11 | 28 | 6.30 | -4.64 | 1.66 | -1.92 | -0.81 | 530 |
| 20261221/23 | 12 | 11 | 4.19 | -21.89 | -17.70 | -20.29 | -1.02 | 507 |
| 20261222/00 | 11 | 16 | 2.48 | 4.97 | 7.44 | 5.96 | +0.62 | 532 |
| 20261222/01 | 12 | 10 | 3.24 | -7.49 | -4.25 | -6.17 | -1.03 | 595 |
| 20261222/02 | 12 | 8 | 2.70 | -0.22 | 2.48 | 0.86 | +0.80 | 619 |
| 20261222/03 | 13 | 10 | 3.76 | 0.78 | 4.53 | 2.39 | -0.25 | 554 |
| 20261222/04 | 13 | 11 | 2.23 | -4.72 | -2.49 | -3.79 | -1.41 | 673 |
| 20261222/04 | 10 | 6 | 1.48 | -3.51 | -2.02 | -2.91 | -0.04 | 692 |
| 20261222/05 | 13 | 25 | 4.66 | 2.68 | 7.35 | 4.63 | -0.10 | 614 |
| 20261222/06 | 11 | 14 | 5.90 | 2.87 | 8.77 | 5.60 | -0.65 | 696 |
| 20261222/07 | 13 | 5 | 3.76 | -6.45 | -2.69 | -4.81 | -2.78 | 688 |
| 20261222/08 | 14 | 14 | 2.73 | -2.77 | -0.04 | -1.72 | -1.97 | 606 |
| 20261222/09 | 12 | 13 | 2.05 | 2.29 | 4.33 | 3.01 | -0.70 | 682 |
| 20261222/10 | 11 | 1 | 0.43 | -1.23 | -0.80 | -1.07 | +0.65 | 654 |
| 20261222/10 | 13 | 10 | 2.42 | -2.01 | 0.41 | -1.12 | +0.58 | 690 |
| 20261222/11 | 11 | 19 | 2.67 | -9.46 | -6.79 | -8.42 | -0.74 | 664 |
| 20261222/12 | 12 | 10 | 4.42 | -4.87 | -0.44 | -3.14 | +1.14 | 665 |
| 20261222/13 | 13 | 19 | 7.85 | -31.88 | -24.03 | -28.16 | +0.09 | 583 |
| 20261222/14 | 13 | 14 | 3.83 | 3.82 | 7.66 | 6.02 | -1.67 | 627 |
| 20261222/15 | 14 | 0 | 0.95 | 5.02 | 5.97 | 5.47 | +nan | 632 |
| 20261222/15 | 15 | 4 | 1.37 | -3.28 | -1.90 | -2.73 | -0.75 | 632 |
| 20261222/16 | 16 | 7 | 3.97 | -5.10 | -1.14 | -3.38 | -0.45 | 618 |
| 20261222/17 | 13 | 10 | 4.91 | -5.09 | -0.18 | -2.37 | -2.13 | 694 |
| 20261222/18 | 17 | 2 | 2.95 | -7.73 | -4.78 | -6.55 | -1.37 | 706 |
| 20261222/19 | 15 | 6 | 4.73 | -18.26 | -13.53 | -15.59 | -2.36 | 636 |
| 20261222/20 | 14 | 3 | 3.08 | 0.34 | 3.42 | 1.61 | -2.13 | 616 |
| 20261222/20 | 11 | 0 | 0.04 | -0.00 | 0.04 | 0.01 | +nan | 616 |
| 20261222/21 | 12 | 2 | 5.39 | 11.26 | 16.64 | 14.58 | +1.00 | 622 |
| 20261222/22 | 12 | 4 | 4.53 | -0.47 | 4.06 | 1.95 | +1.14 | 625 |
| 20261222/23 | 12 | 4 | 4.07 | -1.24 | 2.83 | 1.24 | -1.47 | 606 |
| 20261223/00 | 11 | 3 | 2.78 | -0.79 | 2.00 | 0.39 | +0.61 | 631 |
| 20261223/01 | 12 | 2 | 4.40 | -5.09 | -0.70 | -3.12 | -4.00 | 680 |
| 20261223/02 | 11 | 0 | 2.64 | -1.23 | 1.41 | -0.19 | +nan | 679 |
| 20261223/03 | 9 | 1 | 0.94 | 1.63 | 2.57 | 2.05 | +0.50 | 664 |
| 20261223/04 | 12 | 7 | 2.76 | -3.66 | -0.90 | -2.63 | -1.69 | 723 |
| 20261223/05 | 11 | 2 | 4.28 | -4.34 | -0.06 | -2.54 | -1.50 | 726 |
| 20261223/06 | 10 | 22 | 5.36 | -15.44 | -10.09 | -13.05 | -3.53 | 721 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.23 | -36.88 | -28.65 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.73 | -32.00 | -26.27 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 9.79 | -30.93 | -21.14 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.78 | -21.16 | -19.38 |
| Will Trump veto the chip export bill? | 7.86 | -24.40 | -16.53 |
| Will Japan Q4 GDP growth (annualized) be between 0.0% and 0.8%? | 4.76 | -20.32 | -15.56 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between 0.1% and 0.3%? | 5.90 | -20.00 | -14.10 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.19 | -0.08 | 6.11 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 5.81 | 1.25 | 7.06 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 17.01 | -8.83 | 8.17 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 17.32 | -6.13 | 11.19 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will the median home value in the US be less than $403,000 on December 31? | 12.51 | 1.37 | 13.88 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 10.93 | 8.71 | 19.64 |