# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 229 (196.8 h of data).
- **Reward:** $324.88 (pessimistic $121.10, optimistic $486.87).
- **Fill PnL** (marked to mid): $-436.06 on 990 fills, $21,717 traded.
- **Net:** $-111.18, pessimistic $-314.96. That is about $-14 per day (pessimistic $-38).
- **Hours with a positive net:** 136 of 229.

- **Open inventory now:** $791.38 across 43 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-162.57, pessimistic $-366.35. Inventory at liquidation $739.99 against $791.38 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -11.12% (pessimistic -31.50%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 17 markets with about $1,900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $42.06 (pessimistic $14.34, optimistic $59.77).
- **Fill PnL** (marked to mid): $13.06 on 158 fills, $3,647 traded.
- **Net:** $55.12, pessimistic $27.40. That is about $65 per day (pessimistic $32).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 11.39 | -129.23 | -117.84 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 8.24 | -66.62 | -58.37 |
| US strike on Cuba by December 31? | 4.60 | -60.98 | -56.39 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.12 | -44.46 | -33.33 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 8.01 | -37.85 | -29.84 |
| Will the Houthis successfully target shipping by December 31, 2026? | 1.88 | -22.25 | -20.37 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.41 | -21.84 | -18.43 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 12.83 | -31.24 | -18.41 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.76 |
| Will no company have an AI model hit 1550 on Chatbot Arena in 2026? | 22.99 | -8.83 | 14.16 |
| Will Spider-Man die in Avengers: Doomsday? | 4.37 | 12.50 | 16.86 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 4.08 | 18.09 | 22.17 |
| Israel x Iran ceasefire continues through January 31, 2027? | 1.24 | 23.93 | 25.17 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 16.59 | 18.91 | 35.49 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 15.52 | 22.89 | 38.41 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.80 | 51.18 | 71.98 |