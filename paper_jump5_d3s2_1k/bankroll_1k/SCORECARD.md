# Paper trading: rewards bot, bankroll $1,000 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), 1 tick behind the best, quotes pulled 60 s after a 5c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261219/19.

## Since start
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $1.88 (pessimistic $0.81, optimistic $3.02).
- **Fill PnL** (marked to mid): $-18.59 on 4 fills, $139 traded.
- **Net:** $-16.71, pessimistic $-17.78. That is about $-201 per day (pessimistic $-213).
- **Hours with a positive net:** 1 of 2.

- **Open inventory now:** $59.58 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-21.12, pessimistic $-22.19. Inventory at liquidation $55.17 against $59.58 at mid.
- **Bankroll:** $1,000, fixed (profits not reinvested). Net since start = -1.67% (pessimistic -1.78%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 2 (2.0 h of data).
- **Reward:** $1.88 (pessimistic $0.81, optimistic $3.02).
- **Fill PnL** (marked to mid): $-18.59 on 4 fills, $139 traded.
- **Net:** $-16.71, pessimistic $-17.78. That is about $-201 per day (pessimistic $-213).
- **Hours with a positive net:** 1 of 2.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261219/19 | 10 | 4 | 1.42 | -19.59 | -18.17 | -19.02 | -8.09 | 59 |
| 20261219/20 | 10 | 0 | 0.46 | 1.00 | 1.46 | 1.24 | +nan | 60 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.21 | -15.00 | -14.79 |
| Teyonah Parris as Monica Rambeau? | 0.58 | -3.59 | -3.01 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.35 | 0.00 | 0.35 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.71 | 0.00 | 0.71 |
| Will David Lisnard win the most votes in the first round of the 2027 French pres | 0.21 | -15.00 | -14.79 |
| Teyonah Parris as Monica Rambeau? | 0.58 | -3.59 | -3.01 |
| Will the US national average gas price be between $3.3300 and $3.3399 on Decembe | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.03 | 0.00 | 0.03 |
| Will Japan Q4 GDP growth (annualized) be between 0.8% and 1.6%? | 0.35 | 0.00 | 0.35 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.71 | 0.00 | 0.71 |