# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 12 (10.1 h of data).
- **Reward:** $9.11 (pessimistic $3.72, optimistic $15.64).
- **Fill PnL** (marked to mid): $-10.23 on 7 fills, $206 traded.
- **Net:** $-1.12, pessimistic $-6.51. That is about $-3 per day (pessimistic $-15).
- **Hours with a positive net:** 9 of 12.

- **Open inventory now:** $35.02 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-2.32, pessimistic $-7.71. Inventory at liquidation $33.82 against $35.02 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.22% (pessimistic -1.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 12 (10.1 h of data).
- **Reward:** $9.11 (pessimistic $3.72, optimistic $15.64).
- **Fill PnL** (marked to mid): $-10.23 on 7 fills, $206 traded.
- **Net:** $-1.12, pessimistic $-6.51. That is about $-3 per day (pessimistic $-15).
- **Hours with a positive net:** 9 of 12.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will PPI YoY be 5.2% or less in December? | 0.11 | -7.00 | -6.89 |
| Teyonah Parris as Monica Rambeau? | 0.55 | -3.59 | -3.04 |
| Will the Ornn H100 Index be between $2.50 and $3.00 on December 31, 2026? | 0.02 | 0.00 | 0.02 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 0.11 | 0.00 | 0.11 |
| Howard Lutnick out as Secretary of Commerce by March 31, 2027? | 0.12 | 0.00 | 0.12 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 0.12 | 0.00 | 0.12 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.16 | 0.00 | 0.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 0.21 | 0.00 | 0.21 |
| Will 4 Jensen Huang affairs be reported by December 31? | 0.21 | 0.00 | 0.21 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.45 | 0.00 | 0.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.72 | 0.00 | 0.72 |
| Will India’s Unemployment Rate increase in December? | 0.96 | 0.00 | 0.96 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 1.04 | 0.00 | 1.04 |
| Will the average Ornn B200 rental price in December 2026 be above $8.40? | 0.78 | 0.36 | 1.14 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 1.61 | 0.00 | 1.61 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 2.14 | 0.00 | 2.14 |