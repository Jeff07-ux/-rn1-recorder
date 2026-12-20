# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/14.

## Since start
- **Hours replayed:** 31 (26.4 h of data).
- **Reward:** $103.57 (pessimistic $48.96, optimistic $143.51).
- **Fill PnL** (marked to mid): $-8.74 on 116 fills, $2,094 traded.
- **Net:** $94.84, pessimistic $40.23. That is about $86 per day (pessimistic $37).
- **Hours with a positive net:** 20 of 31.

- **Open inventory now:** $819.33 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $70.71, pessimistic $16.10. Inventory at liquidation $795.20 against $819.33 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = +9.48% (pessimistic +4.02%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 2 markets with about $200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $69.33 (pessimistic $33.28, optimistic $100.07).
- **Fill PnL** (marked to mid): $17.72 on 69 fills, $1,120 traded.
- **Net:** $87.05, pessimistic $51.00. That is about $103 per day (pessimistic $60).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/14 | 10 | 3 | 4.79 | -10.50 | -5.71 | -8.57 | -2.88 | 147 |
| 20261219/15 | 9 | 4 | 8.05 | 3.55 | 11.60 | 7.64 | +1.52 | 225 |
| 20261219/16 | 8 | 0 | 0.61 | 6.27 | 6.87 | 6.55 | +nan | 231 |
| 20261219/16 | 9 | 12 | 4.53 | -6.65 | -2.11 | -4.52 | -2.75 | 263 |
| 20261219/17 | 9 | 16 | 8.79 | -3.64 | 5.15 | 0.37 | -5.46 | 471 |
| 20261219/18 | 6 | 8 | 4.61 | 6.77 | 11.38 | 8.83 | +0.54 | 655 |
| 20261219/19 | 7 | 4 | 2.86 | -22.25 | -19.39 | -21.07 | -1.23 | 665 |
| 20261219/20 | 7 | 0 | 7.29 | 18.31 | 25.61 | 22.13 | +nan | 683 |
| 20261219/21 | 7 | 3 | 5.17 | 2.73 | 7.89 | 5.15 | +0.41 | 725 |
| 20261219/21 | 4 | 1 | 2.27 | -2.11 | 0.16 | -1.01 | -0.50 | 724 |
| 20261219/22 | 4 | 6 | 3.05 | 2.98 | 6.03 | 4.64 | -17.60 | 675 |
| 20261219/23 | 4 | 0 | 3.32 | -6.72 | -3.40 | -4.93 | +nan | 668 |
| 20261220/00 | 3 | 0 | 2.91 | 0.00 | 2.91 | 1.52 | +nan | 668 |
| 20261220/01 | 5 | 4 | 4.14 | 7.90 | 12.04 | 9.85 | -1.32 | 664 |
| 20261220/02 | 4 | 0 | 1.61 | 1.52 | 3.13 | 2.33 | +nan | 666 |
| 20261220/02 | 4 | 0 | 0.01 | 0.00 | 0.01 | 0.01 | +nan | 666 |
| 20261220/03 | 4 | 1 | 1.30 | -1.40 | -0.10 | -0.82 | -4.00 | 692 |
| 20261220/04 | 7 | 10 | 1.28 | 1.87 | 3.15 | 2.41 | -2.81 | 797 |
| 20261220/05 | 7 | 5 | 3.14 | 2.61 | 5.75 | 3.98 | -0.00 | 729 |
| 20261220/06 | 4 | 13 | 3.56 | -6.87 | -3.31 | -5.25 | -2.96 | 705 |
| 20261220/07 | 5 | 0 | 2.44 | -4.39 | -1.95 | -3.30 | +nan | 700 |
| 20261220/08 | 4 | 0 | 0.90 | 0.19 | 1.09 | 0.56 | +nan | 701 |
| 20261220/08 | 4 | 2 | 1.91 | -2.88 | -0.97 | -2.04 | -2.00 | 731 |
| 20261220/09 | 5 | 2 | 4.84 | -17.61 | -12.77 | -15.62 | +0.02 | 780 |
| 20261220/10 | 6 | 1 | 7.48 | -4.32 | 3.16 | -0.49 | +0.35 | 776 |
| 20261220/11 | 7 | 7 | 4.17 | 7.46 | 11.63 | 9.09 | -3.36 | 893 |
| 20261220/12 | 6 | 4 | 3.42 | -5.24 | -1.81 | -3.77 | -1.25 | 871 |
| 20261220/13 | 6 | 5 | 1.02 | -8.61 | -7.59 | -8.21 | +2.75 | 858 |
| 20261220/17 | 4 | 0 | 0.14 | 1.41 | 1.55 | 1.47 | +nan | 859 |
| 20261220/18 | 4 | 4 | 3.08 | 3.37 | 6.44 | 5.37 | -1.78 | 857 |
| 20261220/19 | 2 | 1 | 0.87 | 27.51 | 28.38 | 27.94 | -2.00 | 819 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Teyonah Parris as Monica Rambeau? | 2.26 | -12.56 | -10.29 |
| Will PPI YoY be 5.2% or less in December? | 3.13 | -10.80 | -7.67 |
| Will Germany GDP growth in Q4 2026 be at least 1.9%? | 2.22 | -6.69 | -4.47 |
| Will the median home value in the US be less than $403,000 on December 31? | 7.63 | -11.83 | -4.20 |
| Will the Bank of Mexico make no change to the target for the overnight interbank | 1.67 | -5.50 | -3.83 |
| Will "ELDEN RING" win Hall of Fame at the 2026 Steam Awards? | 3.88 | -4.44 | -0.56 |
| Will Vox have 4 ministers in the next Spanish government? | 0.03 | 0.00 | 0.03 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.04 | 0.00 | 0.04 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.18 | 2.70 | 4.88 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 6.15 | -0.08 | 6.07 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 5.33 | 1.50 | 6.83 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.98 | 9.00 | 9.98 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will Spider-Man die in Avengers: Doomsday? | 15.08 | 0.55 | 15.63 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 5.90 | 14.20 | 20.11 |
| Will "TCG Card Shop Simulator" win This Is My Job Now at the 2026 Steam Awards? | 2.52 | 18.48 | 21.01 |