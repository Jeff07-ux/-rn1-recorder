# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $10.08 (pessimistic $6.86, optimistic $12.20).
- **Fill PnL** (marked to mid): $-5.35 on 5 fills, $196 traded.
- **Net:** $4.73, pessimistic $1.51. That is about $57 per day (pessimistic $18).
- **Hours with a positive net:** 1 of 2.

- **Open inventory now:** $190.16 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $1.83, pessimistic $-1.39. Inventory at liquidation $187.26 against $190.16 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.95% (pessimistic +0.30%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $10.08 (pessimistic $6.86, optimistic $12.20).
- **Fill PnL** (marked to mid): $-5.35 on 5 fills, $196 traded.
- **Net:** $4.73, pessimistic $1.51. That is about $57 per day (pessimistic $18).
- **Hours with a positive net:** 1 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 4 | 3 | 4.87 | -6.53 | -1.66 | -3.13 | -5.73 | 185 |
| 20261223/17 | 4 | 2 | 5.22 | 1.18 | 6.40 | 4.64 | +4.50 | 190 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 1.26 | -7.00 | -5.74 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.49 | 0.00 | 0.49 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 1.77 | 0.00 | 1.77 |
| Will Trump veto the chip export bill? | 5.49 | 1.65 | 7.14 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 1.26 | -7.00 | -5.74 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.49 | 0.00 | 0.49 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 1.77 | 0.00 | 1.77 |
| Will Trump veto the chip export bill? | 5.49 | 1.65 | 7.14 |