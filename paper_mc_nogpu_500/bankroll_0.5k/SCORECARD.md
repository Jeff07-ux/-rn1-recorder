# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $4.97 (pessimistic $3.46, optimistic $6.44).
- **Fill PnL** (marked to mid): $-7.03 on 7 fills, $76 traded.
- **Net:** $-2.05, pessimistic $-3.57. That is about $-49 per day (pessimistic $-86).
- **Hours with a positive net:** 0 of 1.

- **Open inventory now:** $68.76 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-15.45, pessimistic $-16.97. Inventory at liquidation $55.36 against $68.76 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.41% (pessimistic -0.71%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $4.97 (pessimistic $3.46, optimistic $6.44).
- **Fill PnL** (marked to mid): $-7.03 on 7 fills, $76 traded.
- **Net:** $-2.05, pessimistic $-3.57. That is about $-49 per day (pessimistic $-86).
- **Hours with a positive net:** 0 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 7 | 4.97 | -7.03 | -2.05 | -3.57 | -5.90 | 69 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will India’s Unemployment Rate increase in December? | 0.45 | -9.50 | -9.05 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.49 | 0.00 | 0.49 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will Trump veto the chip export bill? | 2.51 | 2.47 | 4.98 |
| Will India’s Unemployment Rate increase in December? | 0.45 | -9.50 | -9.05 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 0.49 | 0.00 | 0.49 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will Trump veto the chip export bill? | 2.51 | 2.47 | 4.98 |