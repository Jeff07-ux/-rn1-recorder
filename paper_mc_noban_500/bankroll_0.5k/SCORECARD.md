# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 5 (4.0 h of data).
- **Reward:** $20.14 (pessimistic $11.31, optimistic $24.42).
- **Fill PnL** (marked to mid): $-22.83 on 10 fills, $243 traded.
- **Net:** $-2.70, pessimistic $-11.53. That is about $-16 per day (pessimistic $-68).
- **Hours with a positive net:** 2 of 5.

- **Open inventory now:** $183.42 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-11.93, pessimistic $-20.76. Inventory at liquidation $174.19 against $183.42 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.54% (pessimistic -2.31%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.0 h of data).
- **Reward:** $20.14 (pessimistic $11.31, optimistic $24.42).
- **Fill PnL** (marked to mid): $-22.83 on 10 fills, $243 traded.
- **Net:** $-2.70, pessimistic $-11.53. That is about $-16 per day (pessimistic $-68).
- **Hours with a positive net:** 2 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 4 | 3 | 4.87 | -6.53 | -1.66 | -3.13 | -5.73 | 185 |
| 20261223/17 | 4 | 2 | 5.22 | 1.18 | 6.40 | 4.64 | +4.50 | 190 |
| 20261223/18 | 4 | 1 | 5.04 | -12.95 | -7.91 | -10.60 | +5.50 | 174 |
| 20261223/19 | 4 | 4 | 4.85 | -3.54 | 1.32 | -1.51 | -3.50 | 184 |
| 20261223/19 | 4 | 0 | 0.16 | -1.00 | -0.84 | -0.93 | +nan | 183 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 4.33 | -19.00 | -14.67 |
| Trump tries to fire Warsh by December 31, 2027? | 1.05 | -6.00 | -4.95 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.49 | 0.00 | 0.49 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 1.27 | 0.00 | 1.27 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 2.80 | 0.00 | 2.80 |
| Trump tries to fire Warsh by December 31, 2027? | 1.05 | -6.00 | -4.95 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.49 | 0.00 | 0.49 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 1.27 | 0.00 | 1.27 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 2.80 | 0.00 | 2.80 |
| Will Trump veto the chip export bill? | 8.45 | 2.17 | 10.62 |