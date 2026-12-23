# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $10.60 (pessimistic $7.17, optimistic $12.73).
- **Fill PnL** (marked to mid): $-4.35 on 11 fills, $90 traded.
- **Net:** $6.25, pessimistic $2.82. That is about $75 per day (pessimistic $34).
- **Hours with a positive net:** 1 of 2.

- **Open inventory now:** $65.56 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $3.15, pessimistic $-0.28. Inventory at liquidation $62.46 against $65.56 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +1.25% (pessimistic +0.56%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $10.60 (pessimistic $7.17, optimistic $12.73).
- **Fill PnL** (marked to mid): $-4.35 on 11 fills, $90 traded.
- **Net:** $6.25, pessimistic $2.82. That is about $75 per day (pessimistic $34).
- **Hours with a positive net:** 1 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 7 | 4.97 | -7.03 | -2.05 | -3.57 | -5.90 | 69 |
| 20261223/17 | 5 | 4 | 5.62 | 2.68 | 8.30 | 6.39 | +2.17 | 66 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will India’s Unemployment Rate increase in December? | 1.09 | -6.00 | -4.91 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.49 | 0.00 | 0.49 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 1.36 | 0.00 | 1.36 |
| O/U 5.5 Rounds | 1.60 | 0.00 | 1.60 |
| Will Trump veto the chip export bill? | 5.49 | 1.65 | 7.14 |
| Will India’s Unemployment Rate increase in December? | 1.09 | -6.00 | -4.91 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.49 | 0.00 | 0.49 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 1.36 | 0.00 | 1.36 |
| O/U 5.5 Rounds | 1.60 | 0.00 | 1.60 |
| Will Trump veto the chip export bill? | 5.49 | 1.65 | 7.14 |