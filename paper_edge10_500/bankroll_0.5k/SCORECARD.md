# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261222/03.

## Since start
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $2.53 (pessimistic $0.95, optimistic $4.01).
- **Fill PnL** (marked to mid): $-4.55 on 3 fills, $95 traded.
- **Net:** $-2.02, pessimistic $-3.60. That is about $-16 per day (pessimistic $-29).
- **Hours with a positive net:** 2 of 3.

- **Open inventory now:** $90.45 across 1 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-3.05, pessimistic $-4.63. Inventory at liquidation $89.42 against $90.45 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -0.40% (pessimistic -0.72%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 3 (3.0 h of data).
- **Reward:** $2.53 (pessimistic $0.95, optimistic $4.01).
- **Fill PnL** (marked to mid): $-4.55 on 3 fills, $95 traded.
- **Net:** $-2.02, pessimistic $-3.60. That is about $-16 per day (pessimistic $-29).
- **Hours with a positive net:** 2 of 3.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/03 | 5 | 0 | 0.93 | 0.00 | 0.93 | 0.46 | +nan | 0 |
| 20261222/04 | 5 | 3 | 0.80 | -4.35 | -3.55 | -4.04 | -4.85 | 91 |
| 20261222/05 | 5 | 0 | 0.80 | -0.20 | 0.60 | -0.01 | +nan | 90 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H200 rental price in January 2027 be above $6.50? | 0.41 | -4.55 | -4.14 |
| Will Gwynne Shotwell be TIME's CEO of the Year for 2026? | 0.02 | 0.00 | 0.02 |
| Will the median home value in Austin Metro be less than $397,000 on December 31? | 0.05 | 0.00 | 0.05 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.07 | 0.00 | 0.07 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.09 | 0.00 | 0.09 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.20 | 0.00 | 0.20 |
| Will Trump resign by end of 2027? | 0.21 | 0.00 | 0.21 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.05 | 0.00 | 0.05 |
| Will the average Ornn H200 rental price in February 2027 be above $7.00? | 0.07 | 0.00 | 0.07 |
| Will Jordan Bardella win the most votes in the first round of the 2027 French pr | 0.09 | 0.00 | 0.09 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.20 | 0.00 | 0.20 |
| Will Trump resign by end of 2027? | 0.21 | 0.00 | 0.21 |
| Will Jugoslav Gašić be the next Prime Minister of Serbia? | 0.24 | 0.00 | 0.24 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.33 | 0.00 | 0.33 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.85 | 0.00 | 0.85 |