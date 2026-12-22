# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 12 (10.8 h of data).
- **Reward:** $33.20 (pessimistic $13.14, optimistic $44.85).
- **Fill PnL** (marked to mid): $-93.25 on 56 fills, $1,122 traded.
- **Net:** $-60.05, pessimistic $-80.11. That is about $-133 per day (pessimistic $-178).
- **Hours with a positive net:** 3 of 12.

- **Open inventory now:** $219.27 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-66.03, pessimistic $-86.09. Inventory at liquidation $213.29 against $219.27 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -12.01% (pessimistic -16.02%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 4 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 12 (10.8 h of data).
- **Reward:** $33.20 (pessimistic $13.14, optimistic $44.85).
- **Fill PnL** (marked to mid): $-93.25 on 56 fills, $1,122 traded.
- **Net:** $-60.05, pessimistic $-80.11. That is about $-133 per day (pessimistic $-178).
- **Hours with a positive net:** 3 of 12.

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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.63 | -13.00 | -11.37 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.58 | -25.81 | -10.24 |
| Will 4 Jensen Huang affairs be reported by December 31? | 1.76 | -6.61 | -4.85 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 2.94 | -3.83 | -0.89 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 0.97 | -1.26 | -0.29 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Reflection AI be acquired or acquihired before 2028? | 0.11 | 0.00 | 0.11 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 0.97 | -1.26 | -0.29 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.07 | 0.00 | 0.07 |
| Will Reflection AI be acquired or acquihired before 2028? | 0.11 | 0.00 | 0.11 |
| Will Spider-Man die in Avengers: Doomsday? | 0.12 | 0.00 | 0.12 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 0.17 | 0.00 | 0.17 |
| Will the Ornn B200 Index be less than $8.00 on December 31, 2026? | 0.19 | 0.00 | 0.19 |
| Will the average Ornn H200 rental price in January 2027 be above $6.00? | 0.23 | 0.00 | 0.23 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.74 | 0.00 | 1.74 |