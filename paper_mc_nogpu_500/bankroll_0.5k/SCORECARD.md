# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 5 (4.0 h of data).
- **Reward:** $20.37 (pessimistic $11.85, optimistic $25.28).
- **Fill PnL** (marked to mid): $-9.33 on 18 fills, $168 traded.
- **Net:** $11.04, pessimistic $2.52. That is about $65 per day (pessimistic $15).
- **Hours with a positive net:** 3 of 5.

- **Open inventory now:** $102.24 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $5.44, pessimistic $-3.08. Inventory at liquidation $96.64 against $102.24 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.21% (pessimistic +0.50%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 3 markets with about $300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.0 h of data).
- **Reward:** $20.37 (pessimistic $11.85, optimistic $25.28).
- **Fill PnL** (marked to mid): $-9.33 on 18 fills, $168 traded.
- **Net:** $11.04, pessimistic $2.52. That is about $65 per day (pessimistic $15).
- **Hours with a positive net:** 3 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 7 | 4.97 | -7.03 | -2.05 | -3.57 | -5.90 | 69 |
| 20261223/17 | 5 | 4 | 5.62 | 2.68 | 8.30 | 6.39 | +2.17 | 66 |
| 20261223/18 | 5 | 1 | 5.43 | 0.85 | 6.28 | 3.58 | +5.50 | 63 |
| 20261223/19 | 5 | 6 | 4.28 | -5.83 | -1.55 | -3.90 | -2.81 | 102 |
| 20261223/19 | 3 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 102 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Trump tries to fire Warsh by December 31, 2027? | 1.05 | -6.00 | -4.95 |
| Will India’s Unemployment Rate increase in December? | 2.76 | -5.50 | -2.74 |
| Will the US national average gas price be $3.3800+ on December 24? | 0.03 | 0.00 | 0.03 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| O/U 7.5 Rounds | 1.08 | 0.00 | 1.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.16 | 0.00 | 1.16 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| O/U 7.5 Rounds | 1.08 | 0.00 | 1.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.16 | 0.00 | 1.16 |
| O/U 5.5 Rounds | 1.60 | 0.00 | 1.60 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 3.01 | 0.00 | 3.01 |
| Will Trump veto the chip export bill? | 8.45 | 2.17 | 10.62 |