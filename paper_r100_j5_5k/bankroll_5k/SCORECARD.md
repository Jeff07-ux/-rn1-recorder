# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 18 (15.2 h of data).
- **Reward:** $134.03 (pessimistic $54.10, optimistic $198.87).
- **Fill PnL** (marked to mid): $-59.91 on 109 fills, $3,157 traded.
- **Net:** $74.12, pessimistic $-5.82. That is about $117 per day (pessimistic $-9).
- **Hours with a positive net:** 13 of 18.

- **Open inventory now:** $1,920.32 across 32 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $25.68, pessimistic $-54.26. Inventory at liquidation $1,871.88 against $1,920.32 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.48% (pessimistic -0.12%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 33 markets with about $4,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 18 (15.2 h of data).
- **Reward:** $134.03 (pessimistic $54.10, optimistic $198.87).
- **Fill PnL** (marked to mid): $-59.91 on 109 fills, $3,157 traded.
- **Net:** $74.12, pessimistic $-5.82. That is about $117 per day (pessimistic $-9).
- **Hours with a positive net:** 13 of 18.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/15 | 40 | 10 | 12.82 | 2.64 | 15.46 | 8.32 | -0.35 | 288 |
| 20261219/16 | 38 | 0 | 1.41 | 2.77 | 4.18 | 3.32 | +nan | 291 |
| 20261219/16 | 37 | 7 | 7.85 | 3.10 | 10.95 | 6.35 | -0.58 | 273 |
| 20261219/17 | 40 | 6 | 14.15 | 6.81 | 20.96 | 12.16 | -0.97 | 302 |
| 20261219/18 | 37 | 12 | 9.10 | -10.89 | -1.79 | -7.19 | -0.09 | 657 |
| 20261219/19 | 36 | 10 | 12.08 | -21.34 | -9.27 | -18.26 | -0.31 | 738 |
| 20261219/20 | 36 | 2 | 10.14 | 2.28 | 12.42 | 7.08 | +0.38 | 787 |
| 20261219/21 | 38 | 3 | 7.79 | -1.80 | 5.99 | 1.47 | +1.60 | 861 |
| 20261219/21 | 37 | 3 | 5.01 | -3.05 | 1.96 | -0.90 | -0.11 | 909 |
| 20261219/22 | 36 | 0 | 8.92 | 4.84 | 13.75 | 8.61 | +nan | 914 |
| 20261219/23 | 33 | 1 | 7.78 | -2.97 | 4.81 | 0.55 | +0.50 | 923 |
| 20261220/00 | 37 | 11 | 7.25 | -6.38 | 0.88 | -3.24 | -1.04 | 1,183 |
| 20261220/01 | 37 | 7 | 8.02 | -23.46 | -15.45 | -20.16 | -3.35 | 1,304 |
| 20261220/02 | 32 | 9 | 5.56 | 8.15 | 13.71 | 10.29 | +0.85 | 1,370 |
| 20261220/02 | 31 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 1,370 |
| 20261220/03 | 31 | 10 | 3.85 | -12.98 | -9.13 | -11.52 | -1.88 | 1,444 |
| 20261220/04 | 34 | 9 | 5.25 | 0.74 | 5.99 | 2.82 | -2.98 | 1,613 |
| 20261220/05 | 33 | 9 | 7.00 | -8.36 | -1.36 | -5.55 | -2.23 | 1,920 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through December 25, 2026? | 2.88 | -17.47 | -14.59 |
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.48 | -9.50 | -9.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.36 | -8.50 | -8.14 |
| Will PPI YoY be 5.2% or less in December? | 2.33 | -8.40 | -6.07 |
| Will the average Ornn B300 rental price in January 2027 be above $10.50? | 0.38 | -5.00 | -4.62 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 1.71 | -4.52 | -2.81 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 1.06 | -3.60 | -2.54 |
| Will the average Ornn H100 rental price in January 2027 be above $2.70? | 1.49 | 6.04 | 7.54 |
| Will the average Ornn H100 rental price in January 2027 be above $2.80? | 1.01 | 7.00 | 8.01 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 6.85 | 1.23 | 8.08 |
| Will Anthropic have the best AI model at the end of December 2026? | 0.34 | 8.00 | 8.34 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 12.02 | -0.08 | 11.95 |
| Will Spider-Man die in Avengers: Doomsday? | 8.73 | 3.32 | 12.05 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 3.51 | 14.64 | 18.15 |