# Paper trading: rewards bot, bankroll $5,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/15.

## Since start
- **Hours replayed:** 11 (9.2 h of data).
- **Reward:** $97.03 (pessimistic $39.14, optimistic $135.94).
- **Fill PnL** (marked to mid): $-17.62 on 54 fills, $1,398 traded.
- **Net:** $79.41, pessimistic $21.52. That is about $208 per day (pessimistic $56).
- **Hours with a positive net:** 9 of 11.

- **Open inventory now:** $922.89 across 18 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $50.66, pessimistic $-7.23. Inventory at liquidation $894.14 against $922.89 at mid.
- **Bankroll:** $5,000, fixed (profits not reinvested). Net since start = +1.59% (pessimistic +0.43%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 33 markets with about $4,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 11 (9.2 h of data).
- **Reward:** $97.03 (pessimistic $39.14, optimistic $135.94).
- **Fill PnL** (marked to mid): $-17.62 on 54 fills, $1,398 traded.
- **Net:** $79.41, pessimistic $21.52. That is about $208 per day (pessimistic $56).
- **Hours with a positive net:** 9 of 11.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Teyonah Parris as Monica Rambeau? | 2.59 | -16.56 | -13.97 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 1.01 | -4.93 | -3.92 |
| Howard Lutnick out as Secretary of Commerce by February 28, 2027? | 1.05 | -3.63 | -2.58 |
| US x Iran effective ceasefire continues through December 25, 2026? | 1.79 | -3.50 | -1.71 |
| Will the average Ornn H200 rental price in January 2027 be above $5.50? | 1.12 | -1.50 | -0.38 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 1.15 | -1.26 | -0.12 |
| Will 2 Fed rate hikes happen in 2027? | 0.00 | 0.00 | 0.00 |
| Jensen Huang announced resignation or removal again by December 31, 2027? | 0.05 | 0.00 | 0.05 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 4.22 | 0.00 | 4.22 |
| Will the average Ornn H100 rental price in January 2027 be above $2.70? | 1.15 | 3.36 | 4.51 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 2.42 | 2.40 | 4.82 |
| Will Anthropic's valuation hit (HIGH) $2.5T by December 31? | 0.33 | 5.60 | 5.93 |
| Democratic 2028 presidential odds up or down this week? | 7.41 | 0.00 | 7.41 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 6.85 | 1.23 | 8.08 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 12.02 | -0.08 | 11.95 |
| Will Spider-Man die in Avengers: Doomsday? | 8.73 | 3.32 | 12.05 |