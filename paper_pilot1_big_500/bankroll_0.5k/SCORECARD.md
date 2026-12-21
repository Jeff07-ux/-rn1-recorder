# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $20.15 (pessimistic $8.21, optimistic $28.52).
- **Fill PnL** (marked to mid): $-41.76 on 29 fills, $690 traded.
- **Net:** $-21.61, pessimistic $-33.55. That is about $-73 per day (pessimistic $-114).
- **Hours with a positive net:** 3 of 8.

- **Open inventory now:** $279.26 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-28.07, pessimistic $-40.01. Inventory at liquidation $272.80 against $279.26 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -4.32% (pessimistic -6.71%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.1 h of data).
- **Reward:** $20.15 (pessimistic $8.21, optimistic $28.52).
- **Fill PnL** (marked to mid): $-41.76 on 29 fills, $690 traded.
- **Net:** $-21.61, pessimistic $-33.55. That is about $-73 per day (pessimistic $-114).
- **Hours with a positive net:** 3 of 8.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/13 | 4 | 8 | 2.05 | -16.96 | -14.91 | -16.17 | -3.95 | 168 |
| 20261221/14 | 2 | 4 | 2.48 | 3.02 | 5.51 | 3.93 | -2.42 | 170 |
| 20261221/15 | 4 | 0 | 2.45 | -5.39 | -2.94 | -4.37 | +nan | 164 |
| 20261221/15 | 4 | 0 | 1.32 | -2.32 | -1.00 | -1.85 | +nan | 162 |
| 20261221/16 | 4 | 8 | 3.25 | -3.19 | 0.06 | -1.79 | -2.34 | 170 |
| 20261221/17 | 5 | 2 | 4.35 | -14.84 | -10.49 | -13.01 | -20.83 | 199 |
| 20261221/18 | 3 | 1 | 2.13 | 0.98 | 3.12 | 1.81 | +1.50 | 110 |
| 20261221/19 | 5 | 6 | 2.11 | -3.07 | -0.96 | -2.10 | -1.24 | 279 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.63 | -13.00 | -11.37 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 4.36 | -11.37 | -7.01 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 8.73 | -13.65 | -4.92 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 2.66 | -3.83 | -1.17 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Reflection AI be acquired or acquihired before 2028? | 0.11 | 0.00 | 0.11 |
| Will Spider-Man die in Avengers: Doomsday? | 0.12 | 0.00 | 0.12 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.17 | 0.00 | 0.17 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Reflection AI be acquired or acquihired before 2028? | 0.11 | 0.00 | 0.11 |
| Will Spider-Man die in Avengers: Doomsday? | 0.12 | 0.00 | 0.12 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.17 | 0.00 | 0.17 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.19 | 0.00 | 0.19 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.23 | 0.00 | 0.23 |
| Will 4 Jensen Huang affairs be reported by December 31? | 0.30 | 0.10 | 0.40 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.56 | 0.00 | 1.56 |