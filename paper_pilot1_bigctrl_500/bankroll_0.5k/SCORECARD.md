# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $11.55 (pessimistic $4.58, optimistic $16.51).
- **Fill PnL** (marked to mid): $-24.83 on 20 fills, $362 traded.
- **Net:** $-13.28, pessimistic $-20.25. That is about $-78 per day (pessimistic $-119).
- **Hours with a positive net:** 2 of 5.

- **Open inventory now:** $169.87 across 3 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-18.24, pessimistic $-25.21. Inventory at liquidation $164.91 against $169.87 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -2.66% (pessimistic -4.05%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 5 (4.1 h of data).
- **Reward:** $11.55 (pessimistic $4.58, optimistic $16.51).
- **Fill PnL** (marked to mid): $-24.83 on 20 fills, $362 traded.
- **Net:** $-13.28, pessimistic $-20.25. That is about $-78 per day (pessimistic $-119).
- **Hours with a positive net:** 2 of 5.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/13 | 4 | 8 | 2.05 | -16.96 | -14.91 | -16.17 | -3.95 | 168 |
| 20261221/14 | 2 | 4 | 2.48 | 3.02 | 5.51 | 3.93 | -2.42 | 170 |
| 20261221/15 | 4 | 0 | 2.45 | -5.39 | -2.94 | -4.37 | +nan | 164 |
| 20261221/15 | 4 | 0 | 1.32 | -2.32 | -1.00 | -1.85 | +nan | 162 |
| 20261221/16 | 4 | 8 | 3.25 | -3.19 | 0.06 | -1.79 | -2.34 | 170 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 2.99 | -11.20 | -8.21 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.44 | -9.80 | -4.36 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 1.64 | -3.83 | -2.19 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.17 | 0.00 | 0.17 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.19 | 0.00 | 0.19 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.23 | 0.00 | 0.23 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.82 | 0.00 | 0.82 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 2.99 | -11.20 | -8.21 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.44 | -9.80 | -4.36 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 1.64 | -3.83 | -2.19 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.17 | 0.00 | 0.17 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.19 | 0.00 | 0.19 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.23 | 0.00 | 0.23 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.82 | 0.00 | 0.82 |