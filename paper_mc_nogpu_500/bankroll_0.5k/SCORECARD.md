# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 7 (6.0 h of data).
- **Reward:** $30.60 (pessimistic $16.01, optimistic $35.28).
- **Fill PnL** (marked to mid): $-20.45 on 22 fills, $233 traded.
- **Net:** $10.15, pessimistic $-4.43. That is about $40 per day (pessimistic $-18).
- **Hours with a positive net:** 4 of 7.

- **Open inventory now:** $72.58 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-6.55, pessimistic $-21.13. Inventory at liquidation $55.88 against $72.58 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.03% (pessimistic -0.89%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 7 (6.0 h of data).
- **Reward:** $30.60 (pessimistic $16.01, optimistic $35.28).
- **Fill PnL** (marked to mid): $-20.45 on 22 fills, $233 traded.
- **Net:** $10.15, pessimistic $-4.43. That is about $40 per day (pessimistic $-18).
- **Hours with a positive net:** 4 of 7.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 5 | 7 | 4.97 | -7.03 | -2.05 | -3.57 | -5.90 | 69 |
| 20261223/17 | 5 | 4 | 5.62 | 2.68 | 8.30 | 6.39 | +2.17 | 66 |
| 20261223/18 | 5 | 1 | 5.43 | 0.85 | 6.28 | 3.58 | +5.50 | 63 |
| 20261223/19 | 5 | 6 | 4.28 | -5.83 | -1.55 | -3.90 | -2.81 | 102 |
| 20261223/19 | 3 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 102 |
| 20261223/20 | 5 | 2 | 3.45 | 2.09 | 5.54 | 3.43 | +3.44 | 133 |
| 20261223/21 | 5 | 2 | 6.78 | -13.20 | -6.43 | -10.38 | +1.89 | 73 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Trump tries to fire Warsh by December 31, 2027? | 1.56 | -6.00 | -4.44 |
| Will India’s Unemployment Rate increase in December? | 2.76 | -5.50 | -2.74 |
| Will the US national average gas price be $3.3800+ on December 24? | 0.03 | 0.00 | 0.03 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.06 | 0.00 | 0.06 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Trump tries to fire Warsh by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 1.00 | 0.00 | 1.00 |
| O/U 7.5 Rounds | 1.08 | 0.00 | 1.08 |
| O/U 5.5 Rounds | 1.60 | 0.00 | 1.60 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 2.20 | 0.00 | 2.20 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 3.01 | 0.00 | 3.01 |
| Will Trump veto the chip export bill? | 10.89 | -7.62 | 3.27 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |