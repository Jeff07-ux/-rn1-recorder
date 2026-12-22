# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $0.93 (pessimistic $0.46, optimistic $1.86).
- **Fill PnL** (marked to mid): $0.00 on 0 fills, $0 traded.
- **Net:** $0.93, pessimistic $0.46. That is about $22 per day (pessimistic $11).
- **Hours with a positive net:** 1 of 1.

- **Open inventory now:** $0.00 across 0 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $0.93, pessimistic $0.46. Inventory at liquidation $0.00 against $0.00 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +0.19% (pessimistic +0.09%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 1 (1.0 h of data).
- **Reward:** $0.93 (pessimistic $0.46, optimistic $1.86).
- **Fill PnL** (marked to mid): $0.00 on 0 fills, $0 traded.
- **Net:** $0.93, pessimistic $0.46. That is about $22 per day (pessimistic $11).
- **Hours with a positive net:** 1 of 1.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/03 | 5 | 0 | 0.93 | 0.00 | 0.93 | 0.46 | +nan | 0 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will the median home value in Austin Metro be less than $397,000 on December 31? | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.07 | 0.00 | 0.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.74 | 0.00 | 0.74 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will the median home value in Austin Metro be less than $397,000 on December 31? | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.07 | 0.00 | 0.07 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.74 | 0.00 | 0.74 |