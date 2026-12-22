# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 62 (53.4 h of data).
- **Reward:** $53.68 (pessimistic $21.42, optimistic $88.79).
- **Fill PnL** (marked to mid): $-127.96 on 107 fills, $2,941 traded.
- **Net:** $-74.28, pessimistic $-106.54. That is about $-33 per day (pessimistic $-48).
- **Hours with a positive net:** 40 of 62.

- **Open inventory now:** $354.48 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-84.08, pessimistic $-116.34. Inventory at liquidation $344.68 against $354.48 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -14.86% (pessimistic -21.31%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $17.73 (pessimistic $6.76, optimistic $28.37).
- **Fill PnL** (marked to mid): $-82.14 on 57 fills, $1,437 traded.
- **Net:** $-64.42, pessimistic $-75.38. That is about $-74 per day (pessimistic $-86).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261221/02 | 6 | 6 | 1.27 | 6.19 | 7.46 | 6.66 | -0.33 | 190 |
| 20261221/03 | 5 | 3 | 1.12 | 0.57 | 1.69 | 1.00 | +0.75 | 317 |
| 20261221/04 | 5 | 5 | 0.54 | -4.97 | -4.43 | -4.73 | -0.50 | 239 |
| 20261221/04 | 6 | 1 | 0.33 | 1.87 | 2.20 | 2.00 | +1.50 | 190 |
| 20261221/05 | 6 | 7 | 1.01 | -2.62 | -1.60 | -2.22 | -1.78 | 204 |
| 20261221/06 | 6 | 3 | 1.06 | -11.17 | -10.11 | -10.75 | -3.06 | 203 |
| 20261221/07 | 4 | 0 | 0.86 | 1.35 | 2.21 | 1.70 | +nan | 205 |
| 20261221/08 | 4 | 0 | 0.63 | -0.57 | 0.06 | -0.32 | +nan | 204 |
| 20261221/09 | 4 | 3 | 0.51 | -0.16 | 0.35 | 0.03 | +0.50 | 227 |
| 20261221/10 | 3 | 0 | 0.04 | 1.26 | 1.31 | 1.28 | +nan | 228 |
| 20261221/10 | 4 | 2 | 0.68 | -5.36 | -4.68 | -5.10 | -2.00 | 302 |
| 20261221/11 | 2 | 2 | 0.28 | 2.72 | 3.00 | 2.82 | -0.00 | 226 |
| 20261221/12 | 3 | 2 | 0.30 | -0.43 | -0.13 | -0.31 | -0.50 | 191 |
| 20261221/13 | 4 | 7 | 1.42 | -15.77 | -14.35 | -15.23 | -3.95 | 297 |
| 20261221/14 | 4 | 2 | 1.07 | 5.09 | 6.16 | 5.50 | -4.30 | 264 |
| 20261221/15 | 4 | 3 | 0.84 | -0.41 | 0.43 | -0.06 | +0.58 | 280 |
| 20261221/15 | 5 | 0 | 0.65 | -5.22 | -4.57 | -4.95 | +nan | 274 |
| 20261221/16 | 5 | 0 | 1.05 | 1.18 | 2.23 | 1.60 | +nan | 276 |
| 20261221/17 | 5 | 0 | 0.93 | -1.35 | -0.42 | -0.99 | +nan | 274 |
| 20261221/18 | 5 | 1 | 1.07 | 9.67 | 10.75 | 10.09 | +2.00 | 262 |
| 20261221/19 | 5 | 5 | 0.93 | -20.68 | -19.74 | -20.30 | +0.03 | 282 |
| 20261221/20 | 5 | 0 | 1.07 | -1.93 | -0.87 | -1.48 | +nan | 280 |
| 20261221/23 | 6 | 2 | 1.84 | -23.57 | -21.73 | -22.96 | -0.65 | 272 |
| 20261222/00 | 6 | 2 | 1.22 | -8.74 | -7.52 | -8.30 | -1.27 | 299 |
| 20261222/01 | 5 | 8 | 0.78 | 5.51 | 6.29 | 5.79 | -0.26 | 313 |
| 20261222/02 | 7 | 3 | 0.33 | -6.00 | -5.67 | -5.88 | +0.80 | 376 |
| 20261222/03 | 6 | 5 | 0.25 | -10.77 | -10.52 | -10.68 | -1.35 | 381 |
| 20261222/04 | 5 | 2 | 0.48 | 3.42 | 3.90 | 3.59 | -1.75 | 495 |
| 20261222/04 | 4 | 2 | 0.08 | 9.34 | 9.42 | 9.37 | -0.50 | 459 |
| 20261222/05 | 5 | 6 | 0.40 | -20.73 | -20.33 | -20.58 | -1.41 | 354 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 6.29 | -47.80 | -41.51 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 4.76 | -31.54 | -26.78 |
| Will Spider-Man die in Avengers: Doomsday? | 4.58 | -21.86 | -17.28 |
| Anthropic announces its own chip before 2028? | 4.67 | -16.50 | -11.83 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.56 | -13.74 | -11.17 |
| Will PPI YoY be 5.2% or less in December? | 0.59 | -7.00 | -6.41 |
| Teyonah Parris as Monica Rambeau? | 0.55 | -3.59 | -3.04 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.41 | -3.00 | -2.59 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 1.61 | 0.00 | 1.61 |
| Will the median home value in the US be less than $403,000 on December 31? | 2.08 | 0.00 | 2.08 |
| Will India’s Unemployment Rate increase in December? | 2.09 | 0.00 | 2.09 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 2.53 | 0.00 | 2.53 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.48 | 1.58 | 3.06 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 0.46 | 3.42 | 3.88 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 6.04 | 5.72 | 11.75 |
| Will 4 Jensen Huang affairs be reported by December 31? | 2.51 | 10.36 | 12.87 |