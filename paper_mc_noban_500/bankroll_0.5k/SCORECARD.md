# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 6 (5.0 h of data).
- **Reward:** $24.03 (pessimistic $12.82, optimistic $29.16).
- **Fill PnL** (marked to mid): $-17.75 on 12 fills, $278 traded.
- **Net:** $6.29, pessimistic $-4.92. That is about $30 per day (pessimistic $-23).
- **Hours with a positive net:** 3 of 6.

- **Open inventory now:** $217.25 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-3.25, pessimistic $-14.46. Inventory at liquidation $207.71 against $217.25 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +1.26% (pessimistic -0.98%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 6 (5.0 h of data).
- **Reward:** $24.03 (pessimistic $12.82, optimistic $29.16).
- **Fill PnL** (marked to mid): $-17.75 on 12 fills, $278 traded.
- **Net:** $6.29, pessimistic $-4.92. That is about $30 per day (pessimistic $-23).
- **Hours with a positive net:** 3 of 6.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 4 | 3 | 4.87 | -6.53 | -1.66 | -3.13 | -5.73 | 185 |
| 20261223/17 | 4 | 2 | 5.22 | 1.18 | 6.40 | 4.64 | +4.50 | 190 |
| 20261223/18 | 4 | 1 | 5.04 | -12.95 | -7.91 | -10.60 | +5.50 | 174 |
| 20261223/19 | 4 | 4 | 4.85 | -3.54 | 1.32 | -1.51 | -3.50 | 184 |
| 20261223/19 | 4 | 0 | 0.16 | -1.00 | -0.84 | -0.93 | +nan | 183 |
| 20261223/20 | 4 | 2 | 3.90 | 5.09 | 8.98 | 6.61 | +3.44 | 217 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 6.28 | -16.00 | -9.72 |
| Trump tries to fire Warsh by December 31, 2027? | 1.38 | -6.00 | -4.62 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 1.27 | 0.00 | 1.27 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.52 | 0.00 | 1.52 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 2.80 | 0.00 | 2.80 |
| Trump tries to fire Warsh by December 31, 2027? | 1.38 | -6.00 | -4.62 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 1.27 | 0.00 | 1.27 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.52 | 0.00 | 1.52 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 2.80 | 0.00 | 2.80 |
| Will Trump veto the chip export bill? | 9.04 | 4.25 | 13.30 |