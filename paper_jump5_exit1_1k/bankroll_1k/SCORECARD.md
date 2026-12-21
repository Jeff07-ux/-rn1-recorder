# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 36 (30.4 h of data).
- **Reward:** $162.40 (pessimistic $76.83, optimistic $213.53).
- **Fill PnL** (marked to mid): $-132.02 on 239 fills, $3,511 traded.
- **Net:** $30.38, pessimistic $-55.20. That is about $24 per day (pessimistic $-44).
- **Hours with a positive net:** 19 of 36.

- **Open inventory now:** $566.21 across 21 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $3.83, pessimistic $-81.75. Inventory at liquidation $539.66 against $566.21 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +3.04% (pessimistic -5.52%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $96.99 (pessimistic $44.65, optimistic $127.25).
- **Fill PnL** (marked to mid): $-99.52 on 166 fills, $2,247 traded.
- **Net:** $-2.53, pessimistic $-54.88. That is about $-3 per day (pessimistic $-65).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 10 | 3 | 8.83 | 0.33 | 9.15 | 5.09 | +1.39 | 7 |
| 20261219/16 | 9 | 0 | 0.73 | -0.15 | 0.58 | 0.18 | +nan | 7 |
| 20261219/16 | 10 | 11 | 5.20 | -8.23 | -3.03 | -5.72 | -2.13 | 103 |
| 20261219/17 | 9 | 21 | 8.84 | -1.36 | 7.48 | 2.72 | -4.22 | 245 |
| 20261219/18 | 8 | 12 | 6.15 | 7.24 | 13.39 | 9.92 | +0.08 | 345 |
| 20261219/19 | 8 | 12 | 4.39 | -27.21 | -22.82 | -25.55 | -3.84 | 351 |
| 20261219/20 | 10 | 3 | 7.87 | 14.13 | 22.00 | 18.27 | -2.62 | 353 |
| 20261219/21 | 10 | 3 | 6.49 | 2.58 | 9.07 | 5.58 | +0.41 | 395 |
| 20261219/21 | 8 | 2 | 2.71 | -11.80 | -9.08 | -10.51 | -8.85 | 464 |
| 20261219/22 | 9 | 2 | 6.49 | -11.44 | -4.94 | -7.75 | -12.10 | 475 |
| 20261219/23 | 5 | 1 | 3.69 | 3.20 | 6.89 | 5.13 | -1.50 | 464 |
| 20261220/00 | 5 | 3 | 4.03 | 0.19 | 4.22 | 2.31 | +0.50 | 434 |
| 20261220/01 | 7 | 1 | 6.03 | 2.54 | 8.57 | 5.49 | +4.50 | 444 |
| 20261220/02 | 5 | 1 | 2.26 | -5.37 | -3.11 | -4.35 | -9.50 | 420 |
| 20261220/02 | 5 | 0 | 0.02 | 0.00 | 0.02 | 0.01 | +nan | 420 |
| 20261220/03 | 6 | 1 | 1.96 | -1.40 | 0.56 | -0.51 | -4.00 | 447 |
| 20261220/04 | 9 | 15 | 1.98 | 9.31 | 11.29 | 10.15 | -2.48 | 515 |
| 20261220/05 | 9 | 15 | 5.15 | 3.08 | 8.22 | 5.35 | +0.24 | 450 |
| 20261220/06 | 8 | 24 | 5.34 | -14.02 | -8.68 | -11.56 | -2.19 | 544 |
| 20261220/07 | 8 | 0 | 4.72 | -4.92 | -0.20 | -3.01 | +nan | 539 |
| 20261220/08 | 6 | 7 | 1.60 | -4.08 | -2.48 | -3.39 | -4.42 | 549 |
| 20261220/08 | 8 | 3 | 2.24 | -2.60 | -0.37 | -1.58 | -1.68 | 571 |
| 20261220/09 | 9 | 8 | 8.71 | -12.98 | -4.27 | -9.16 | +1.05 | 644 |
| 20261220/10 | 9 | 1 | 9.25 | 1.10 | 10.34 | 5.49 | +0.35 | 645 |
| 20261220/11 | 10 | 11 | 7.62 | 10.21 | 17.84 | 13.51 | -4.65 | 711 |
| 20261220/12 | 9 | 24 | 6.19 | -23.08 | -16.88 | -20.24 | -5.86 | 760 |
| 20261220/13 | 9 | 14 | 2.95 | -8.92 | -5.97 | -7.57 | +0.55 | 689 |
| 20261220/17 | 5 | 0 | 0.19 | 1.75 | 1.93 | 1.81 | +nan | 691 |
| 20261220/18 | 5 | 7 | 3.56 | -3.58 | -0.01 | -1.89 | -6.92 | 658 |
| 20261220/19 | 5 | 4 | 5.13 | 17.38 | 22.51 | 19.55 | -2.55 | 618 |
| 20261220/20 | 6 | 2 | 7.05 | -31.77 | -24.71 | -27.82 | -0.50 | 645 |
| 20261220/21 | 5 | 6 | 2.11 | -4.41 | -2.30 | -3.55 | -0.44 | 614 |
| 20261220/22 | 7 | 15 | 3.63 | -21.44 | -17.81 | -19.87 | -0.99 | 540 |
| 20261220/23 | 6 | 0 | 1.52 | -0.23 | 1.29 | 0.47 | +nan | 539 |
| 20261220/23 | 6 | 4 | 3.96 | -11.39 | -7.43 | -9.32 | -8.88 | 601 |
| 20261221/00 | 5 | 3 | 3.81 | 5.31 | 9.13 | 7.10 | -2.50 | 566 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.73 | -32.00 | -26.27 |
| Will Spider-Man die in Avengers: Doomsday? | 24.51 | -47.93 | -23.42 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 2.03 | -12.57 | -10.54 |
| Will PPI YoY be 5.2% or less in December? | 4.35 | -14.30 | -9.95 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 1.50 | -5.19 | -3.69 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 3.57 | -6.60 | -3.03 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.11 | -8.82 | -2.72 |
| Will "Big Walk" win Sit Back and Relax at the 2026 Steam Awards? | 2.91 | -5.60 | -2.69 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.82 | 0.41 | 5.23 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 5.34 | 0.00 | 5.34 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.19 | -0.08 | 6.11 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 5.56 | 1.27 | 6.83 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 3.13 | 9.14 | 12.27 |
| Will the median home value in the US be less than $403,000 on December 31? | 8.55 | 4.69 | 13.24 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 6.52 | 10.05 | 16.57 |