# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $16.03 (pessimistic $9.90, optimistic $19.80).
- **Fill PnL** (marked to mid): $-3.50 on 12 fills, $91 traded.
- **Net:** $12.53, pessimistic $6.40. That is about $100 per day (pessimistic $51).
- **Hours with a positive net:** 2 of 3.

- **Open inventory now:** $63.28 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $10.73, pessimistic $4.60. Inventory at liquidation $61.48 against $63.28 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.51% (pessimistic +1.28%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $16.03 (pessimistic $9.90, optimistic $19.80).
- **Fill PnL** (marked to mid): $-3.50 on 12 fills, $91 traded.
- **Net:** $12.53, pessimistic $6.40. That is about $100 per day (pessimistic $51).
- **Hours with a positive net:** 2 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 7 | 4.97 | -7.03 | -2.05 | -3.57 | -5.90 | 69 |
| 20261223/17 | 5 | 4 | 5.62 | 2.68 | 8.30 | 6.39 | +2.17 | 66 |
| 20261223/18 | 5 | 1 | 5.43 | 0.85 | 6.28 | 3.58 | +5.50 | 63 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will India’s Unemployment Rate increase in December? | 1.88 | -3.20 | -1.32 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| O/U 7.5 Rounds | 1.08 | 0.00 | 1.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.16 | 0.00 | 1.16 |
| O/U 5.5 Rounds | 1.60 | 0.00 | 1.60 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 2.63 | 0.00 | 2.63 |
| Will Trump veto the chip export bill? | 7.12 | -0.30 | 6.82 |
| Will India’s Unemployment Rate increase in December? | 1.88 | -3.20 | -1.32 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| O/U 7.5 Rounds | 1.08 | 0.00 | 1.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.16 | 0.00 | 1.16 |
| O/U 5.5 Rounds | 1.60 | 0.00 | 1.60 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 2.63 | 0.00 | 2.63 |
| Will Trump veto the chip export bill? | 7.12 | -0.30 | 6.82 |