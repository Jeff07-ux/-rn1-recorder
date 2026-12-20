# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $5.17 (pessimistic $2.20, optimistic $9.38).
- **Fill PnL** (marked to mid): $-3.59 on 3 fills, $89 traded.
- **Net:** $1.58, pessimistic $-1.39. That is about $5 per day (pessimistic $-5).
- **Hours with a positive net:** 6 of 8.

- **Open inventory now:** $24.58 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $0.74, pessimistic $-2.23. Inventory at liquidation $23.74 against $24.58 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.32% (pessimistic -0.28%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $5.17 (pessimistic $2.20, optimistic $9.38).
- **Fill PnL** (marked to mid): $-3.59 on 3 fills, $89 traded.
- **Net:** $1.58, pessimistic $-1.39. That is about $5 per day (pessimistic $-5).
- **Hours with a positive net:** 6 of 8.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Teyonah Parris as Monica Rambeau? | 0.55 | -3.59 | -3.04 |
| Will the Ornn H100 Index be between $2.50 and $3.00 on December 31, 2026? | 0.02 | 0.00 | 0.02 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 0.12 | 0.00 | 0.12 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.14 | 0.00 | 0.14 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.16 | 0.00 | 0.16 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 0.28 | 0.00 | 0.28 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 0.42 | 0.00 | 0.42 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.72 | 0.00 | 0.72 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 0.12 | 0.00 | 0.12 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 0.14 | 0.00 | 0.14 |
| US x Iran effective ceasefire continues through December 25, 2026? | 0.16 | 0.00 | 0.16 |
| Will the median home value in Miami be between $851,000 and $870,000 on December | 0.28 | 0.00 | 0.28 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 0.42 | 0.00 | 0.42 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.72 | 0.00 | 0.72 |
| Will India’s Unemployment Rate increase in December? | 0.96 | 0.00 | 0.96 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 1.79 | 0.00 | 1.79 |