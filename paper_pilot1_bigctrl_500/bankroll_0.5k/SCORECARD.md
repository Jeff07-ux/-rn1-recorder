# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 17 (14.9 h of data).
- **Reward:** $41.57 (pessimistic $16.81, optimistic $56.99).
- **Fill PnL** (marked to mid): $-104.50 on 84 fills, $1,665 traded.
- **Net:** $-62.92, pessimistic $-87.68. That is about $-102 per day (pessimistic $-142).
- **Hours with a positive net:** 6 of 17.

- **Open inventory now:** $153.58 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-70.62, pessimistic $-95.38. Inventory at liquidation $145.88 against $153.58 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -12.58% (pessimistic -17.54%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 17 (14.9 h of data).
- **Reward:** $41.57 (pessimistic $16.81, optimistic $56.99).
- **Fill PnL** (marked to mid): $-104.50 on 84 fills, $1,665 traded.
- **Net:** $-62.92, pessimistic $-87.68. That is about $-102 per day (pessimistic $-142).
- **Hours with a positive net:** 6 of 17.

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
| 20261221/20 | 4 | 11 | 2.74 | -3.57 | -0.83 | -2.46 | +0.05 | 137 |
| 20261221/23 | 4 | 3 | 5.24 | -32.59 | -27.35 | -30.57 | +0.12 | 185 |
| 20261222/00 | 3 | 2 | 2.20 | -12.33 | -10.13 | -11.56 | -1.27 | 185 |
| 20261222/01 | 4 | 11 | 2.87 | -3.00 | -0.13 | -1.98 | -0.66 | 219 |
| 20261222/02 | 5 | 10 | 2.11 | -22.88 | -20.77 | -21.96 | -0.27 | 232 |
| 20261222/03 | 4 | 4 | 1.71 | -4.74 | -3.03 | -3.88 | +1.35 | 206 |
| 20261222/04 | 4 | 2 | 0.73 | 4.71 | 5.43 | 4.97 | -4.01 | 284 |
| 20261222/04 | 5 | 3 | 1.00 | 8.15 | 9.16 | 8.56 | -0.25 | 232 |
| 20261222/05 | 4 | 9 | 2.83 | 3.51 | 6.34 | 4.74 | +0.82 | 154 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.63 | -13.00 | -11.37 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 2.94 | -3.83 | -0.89 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Reflection AI be acquired or acquihired before 2028? | 0.11 | 0.00 | 0.11 |
| Will Spider-Man die in Avengers: Doomsday? | 0.12 | 0.00 | 0.12 |
| Liu Guoliang purged by June 30, 2027? | 0.17 | 0.00 | 0.17 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.23 | 0.00 | 0.23 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.85 | 0.00 | 0.85 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.95 | 0.00 | 0.95 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 2.49 | -1.19 | 1.30 |
| Liu Guoliang purged by December 31, 2027? | 1.55 | -0.10 | 1.45 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.74 | 0.00 | 1.74 |
| Liu Guoliang purged by March 31, 2027? | 2.31 | 2.18 | 4.49 |
| Will 4 Jensen Huang affairs be reported by December 31? | 2.41 | 11.09 | 13.49 |