# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $4.87 (pessimistic $3.39, optimistic $6.12).
- **Fill PnL** (marked to mid): $-6.53 on 3 fills, $192 traded.
- **Net:** $-1.66, pessimistic $-3.13. That is about $-40 per day (pessimistic $-75).
- **Hours with a positive net:** 0 of 1.

- **Open inventory now:** $185.26 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-3.33, pessimistic $-4.80. Inventory at liquidation $183.59 against $185.26 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.33% (pessimistic -0.63%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $4.87 (pessimistic $3.39, optimistic $6.12).
- **Fill PnL** (marked to mid): $-6.53 on 3 fills, $192 traded.
- **Net:** $-1.66, pessimistic $-3.13. That is about $-40 per day (pessimistic $-75).
- **Hours with a positive net:** 0 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 4 | 3 | 4.87 | -6.53 | -1.66 | -3.13 | -5.73 | 185 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 0.85 | -9.00 | -8.15 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.49 | 0.00 | 0.49 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will Trump veto the chip export bill? | 2.51 | 2.47 | 4.98 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 0.85 | -9.00 | -8.15 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.49 | 0.00 | 0.49 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will Trump veto the chip export bill? | 2.51 | 2.47 | 4.98 |