# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 32 (27.4 h of data).
- **Reward:** $30.62 (pessimistic $12.57, optimistic $51.25).
- **Fill PnL** (marked to mid): $-35.69 on 25 fills, $878 traded.
- **Net:** $-5.06, pessimistic $-23.12. That is about $-4 per day (pessimistic $-20).
- **Hours with a positive net:** 25 of 32.

- **Open inventory now:** $169.70 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-7.99, pessimistic $-26.05. Inventory at liquidation $166.77 against $169.70 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -1.01% (pessimistic -4.62%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $25.45 (pessimistic $10.36, optimistic $41.87).
- **Fill PnL** (marked to mid): $-32.10 on 22 fills, $790 traded.
- **Net:** $-6.65, pessimistic $-21.73. That is about $-8 per day (pessimistic $-26).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/19 | 5 | 3 | 1.06 | -3.59 | -2.53 | -3.15 | -1.30 | 25 |
| 20261219/20 | 4 | 0 | 0.36 | 0.00 | 0.36 | 0.14 | +nan | 25 |
| 20261219/21 | 4 | 0 | 0.13 | 0.00 | 0.13 | 0.06 | +nan | 25 |
| 20261219/21 | 4 | 0 | 0.00 | 0.00 | 0.00 | 0.00 | +nan | 25 |
| 20261219/22 | 3 | 0 | 0.86 | 0.00 | 0.86 | 0.30 | +nan | 25 |
| 20261219/23 | 3 | 0 | 0.74 | 0.00 | 0.74 | 0.30 | +nan | 25 |
| 20261220/00 | 3 | 0 | 1.32 | 0.00 | 1.32 | 0.65 | +nan | 25 |
| 20261220/01 | 4 | 0 | 0.70 | 0.00 | 0.70 | 0.32 | +nan | 25 |
| 20261220/02 | 3 | 0 | 1.84 | 0.00 | 1.84 | 0.72 | +nan | 25 |
| 20261220/02 | 3 | 0 | 0.03 | 0.00 | 0.03 | 0.01 | +nan | 25 |
| 20261220/03 | 3 | 1 | 0.89 | 0.36 | 1.25 | 0.69 | +0.00 | 35 |
| 20261220/04 | 5 | 3 | 1.18 | -7.00 | -5.82 | -6.54 | -7.50 | 35 |
| 20261220/05 | 5 | 0 | 1.48 | 0.00 | 1.48 | 0.58 | +nan | 35 |
| 20261220/06 | 4 | 0 | 0.84 | 0.18 | 1.02 | 0.55 | +nan | 35 |
| 20261220/07 | 5 | 0 | 1.29 | -0.18 | 1.11 | 0.34 | +nan | 35 |
| 20261220/08 | 5 | 0 | 0.43 | 0.00 | 0.43 | 0.19 | +nan | 35 |
| 20261220/08 | 5 | 1 | 0.95 | -4.18 | -3.23 | -3.75 | -10.00 | 79 |
| 20261220/09 | 5 | 0 | 2.58 | -1.32 | 1.26 | -0.13 | +nan | 78 |
| 20261220/10 | 5 | 4 | 0.76 | 3.14 | 3.90 | 3.47 | -1.10 | 143 |
| 20261220/11 | 4 | 1 | 0.51 | 2.76 | 3.27 | 2.94 | -1.00 | 75 |
| 20261220/12 | 5 | 0 | 1.60 | 0.00 | 1.60 | 0.64 | +nan | 75 |
| 20261220/13 | 5 | 0 | 1.15 | -0.64 | 0.51 | -0.20 | +nan | 74 |
| 20261220/17 | 5 | 0 | 0.23 | 0.00 | 0.23 | 0.09 | +nan | 74 |
| 20261220/18 | 5 | 0 | 0.63 | 0.00 | 0.63 | 0.19 | +nan | 74 |
| 20261220/19 | 5 | 0 | 1.12 | 0.00 | 1.12 | 0.41 | +nan | 74 |
| 20261220/20 | 6 | 1 | 1.09 | -3.00 | -1.91 | -2.62 | +1.50 | 129 |
| 20261220/21 | 5 | 1 | 1.38 | -0.03 | 1.35 | 0.54 | +0.50 | 180 |
| 20261220/22 | 5 | 2 | 2.00 | -10.89 | -8.89 | -9.94 | -3.00 | 129 |
| 20261220/23 | 5 | 0 | 0.40 | 0.00 | 0.40 | 0.18 | +nan | 129 |
| 20261220/23 | 5 | 1 | 1.00 | -13.00 | -12.00 | -12.60 | -11.50 | 168 |
| 20261221/00 | 5 | 2 | 0.82 | 1.36 | 2.18 | 1.68 | -1.50 | 128 |
| 20261221/01 | 5 | 5 | 1.23 | 0.35 | 1.57 | 0.83 | -0.66 | 170 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.56 | -13.74 | -11.17 |
| Will PPI YoY be 5.2% or less in December? | 0.57 | -7.00 | -6.43 |
| Will Spider-Man die in Avengers: Doomsday? | 1.24 | -7.34 | -6.10 |
| Teyonah Parris as Monica Rambeau? | 0.55 | -3.59 | -3.04 |
| Will UK annual inflation be between 3.2% and 3.4% in December? | 1.09 | -4.00 | -2.91 |
| Anthropic announces its own chip before 2028? | 2.18 | -3.50 | -1.32 |
| Will the Ornn H100 Index be between $2.50 and $3.00 on December 31, 2026? | 0.02 | 0.00 | 0.02 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 0.02 | 0.00 | 0.02 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 1.04 | 0.00 | 1.04 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 1.13 | 0.00 | 1.13 |
| Will India’s Unemployment Rate increase in December? | 1.39 | 0.00 | 1.39 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 1.57 | 0.00 | 1.57 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 1.61 | 0.00 | 1.61 |
| Will the median home value in the US be less than $403,000 on December 31? | 2.08 | 0.00 | 2.08 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 2.52 | 0.00 | 2.52 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 4.96 | 3.48 | 8.44 |