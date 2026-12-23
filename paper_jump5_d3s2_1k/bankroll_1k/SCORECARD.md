# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 88 (75.4 h of data).
- **Reward:** $132.28 (pessimistic $50.41, optimistic $204.28).
- **Fill PnL** (marked to mid): $-137.07 on 350 fills, $7,574 traded.
- **Net:** $-4.79, pessimistic $-86.66. That is about $-2 per day (pessimistic $-28).
- **Hours with a positive net:** 49 of 88.

- **Open inventory now:** $581.60 across 23 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-28.21, pessimistic $-110.08. Inventory at liquidation $558.18 against $581.60 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -0.48% (pessimistic -8.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $50.11 (pessimistic $17.58, optimistic $72.14).
- **Fill PnL** (marked to mid): $-23.40 on 161 fills, $3,690 traded.
- **Net:** $26.72, pessimistic $-5.82. That is about $32 per day (pessimistic $-7).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/09 | 9 | 4 | 0.64 | -0.78 | -0.14 | -0.52 | +0.66 | 262 |
| 20261221/10 | 8 | 0 | 0.10 | 1.07 | 1.17 | 1.11 | +nan | 263 |
| 20261221/10 | 10 | 7 | 1.16 | -5.64 | -4.49 | -5.16 | -1.08 | 296 |
| 20261221/11 | 9 | 2 | 0.53 | -1.98 | -1.45 | -1.78 | -0.00 | 316 |
| 20261221/12 | 11 | 1 | 0.94 | 2.50 | 3.45 | 2.83 | -0.50 | 302 |
| 20261221/13 | 9 | 1 | 1.91 | 1.75 | 3.66 | 2.46 | +2.00 | 325 |
| 20261221/14 | 11 | 4 | 2.83 | -7.83 | -4.99 | -6.77 | -1.43 | 502 |
| 20261221/15 | 10 | 4 | 2.08 | -2.78 | -0.69 | -1.99 | -5.23 | 564 |
| 20261221/15 | 10 | 0 | 1.55 | -0.34 | 1.21 | 0.21 | +nan | 563 |
| 20261221/16 | 12 | 1 | 2.44 | 6.12 | 8.56 | 7.06 | +2.00 | 554 |
| 20261221/17 | 12 | 0 | 1.72 | -7.44 | -5.72 | -6.71 | +nan | 546 |
| 20261221/18 | 10 | 3 | 1.78 | 17.00 | 18.78 | 17.71 | +2.32 | 410 |
| 20261221/19 | 11 | 7 | 2.35 | 4.56 | 6.91 | 5.47 | +2.96 | 449 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.45 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 3.71 | -32.00 | -28.29 |
| Democratic 2028 presidential odds 66-68% on December 25? | 0.27 | -14.60 | -14.33 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.50 | -13.74 | -11.24 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.80 | -9.94 | -9.14 |
| Anthropic announces its own chip before 2028? | 5.78 | -13.50 | -7.72 |
| Will PPI YoY be 5.2% or less in December? | 0.19 | -7.60 | -7.41 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 0.85 | -8.13 | -7.28 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 3.19 | 2.37 | 5.56 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 2.63 | 2.96 | 5.59 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.31 | 2.11 | 6.42 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 8.40 | 10.24 | 18.64 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Will 4 Jensen Huang affairs be reported by December 31? | 8.42 | 17.00 | 25.42 |