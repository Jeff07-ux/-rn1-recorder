# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 23 (19.3 h of data).
- **Reward:** $163.17 (pessimistic $66.13, optimistic $246.97).
- **Fill PnL** (marked to mid): $-70.95 on 150 fills, $4,276 traded.
- **Net:** $92.22, pessimistic $-4.83. That is about $115 per day (pessimistic $-6).
- **Hours with a positive net:** 15 of 23.

- **Open inventory now:** $2,231.85 across 37 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $30.69, pessimistic $-66.36. Inventory at liquidation $2,170.32 against $2,231.85 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.84% (pessimistic -0.10%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 35 markets with about $4,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 23 (19.3 h of data).
- **Reward:** $163.17 (pessimistic $66.13, optimistic $246.97).
- **Fill PnL** (marked to mid): $-70.95 on 150 fills, $4,276 traded.
- **Net:** $92.22, pessimistic $-4.83. That is about $115 per day (pessimistic $-6).
- **Hours with a positive net:** 15 of 23.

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
| 20261220/06 | 34 | 13 | 6.88 | -9.07 | -2.19 | -6.23 | -2.02 | 1,863 |
| 20261220/07 | 36 | 1 | 5.07 | 11.87 | 16.94 | 13.87 | -1.50 | 1,859 |
| 20261220/08 | 37 | 7 | 2.56 | -4.38 | -1.81 | -3.33 | -4.12 | 1,892 |
| 20261220/08 | 39 | 7 | 4.34 | 4.64 | 8.99 | 6.52 | -3.97 | 2,045 |
| 20261220/09 | 35 | 13 | 10.28 | -14.11 | -3.83 | -9.84 | -0.71 | 2,232 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through December 25, 2026? | 3.20 | -18.76 | -15.56 |
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| Will Spider-Man die in Avengers: Doomsday? | 9.85 | -20.07 | -10.22 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.48 | -9.50 | -9.02 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.36 | -8.50 | -8.14 |
| Will PPI YoY be 5.2% or less in December? | 2.95 | -10.80 | -7.85 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 2.96 | -9.07 | -6.11 |
| Will the average Ornn H100 rental price in January 2027 be above $2.90? | 1.02 | -6.00 | -4.98 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 7.65 | 0.36 | 8.01 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 6.85 | 1.23 | 8.08 |
| Will the average Ornn H100 rental price in January 2027 be above $2.70? | 1.84 | 7.39 | 9.23 |
| Democratic 2028 presidential odds up or down this week? | 10.19 | 0.00 | 10.19 |
| Will the average Ornn H100 rental price in January 2027 be above $2.80? | 1.18 | 10.00 | 11.18 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 12.02 | -0.08 | 11.95 |
| Will Anthropic have the best AI model at the end of December 2026? | 0.51 | 19.48 | 19.99 |
| Will the median home value in the US be between $403,000 and $407,000 on Decembe | 5.90 | 14.20 | 20.11 |