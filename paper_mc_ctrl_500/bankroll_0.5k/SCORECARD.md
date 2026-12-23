# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 8 (7.0 h of data).
- **Reward:** $38.33 (pessimistic $18.85, optimistic $43.88).
- **Fill PnL** (marked to mid): $-30.08 on 21 fills, $424 traded.
- **Net:** $8.25, pessimistic $-11.22. That is about $28 per day (pessimistic $-38).
- **Hours with a positive net:** 4 of 8.

- **Open inventory now:** $244.90 across 2 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-10.91, pessimistic $-30.38. Inventory at liquidation $225.74 against $244.90 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +1.65% (pessimistic -2.24%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 8 (7.0 h of data).
- **Reward:** $38.33 (pessimistic $18.85, optimistic $43.88).
- **Fill PnL** (marked to mid): $-30.08 on 21 fills, $424 traded.
- **Net:** $8.25, pessimistic $-11.22. That is about $28 per day (pessimistic $-38).
- **Hours with a positive net:** 4 of 8.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 4 | 3 | 4.87 | -6.53 | -1.66 | -3.13 | -5.73 | 185 |
| 20261223/17 | 4 | 2 | 5.22 | 1.18 | 6.40 | 4.64 | +4.50 | 190 |
| 20261223/18 | 4 | 1 | 5.04 | -12.95 | -7.91 | -10.60 | +5.50 | 174 |
| 20261223/19 | 4 | 4 | 4.85 | -3.54 | 1.32 | -1.51 | -3.50 | 184 |
| 20261223/19 | 4 | 0 | 0.16 | -1.00 | -0.84 | -0.93 | +nan | 183 |
| 20261223/20 | 4 | 2 | 3.90 | 5.09 | 8.98 | 6.61 | +3.44 | 217 |
| 20261223/21 | 5 | 2 | 8.47 | -8.88 | -0.41 | -5.39 | +1.89 | 232 |
| 20261223/22 | 5 | 7 | 5.83 | -3.45 | 2.37 | -0.91 | -1.04 | 245 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 9.70 | -13.00 | -3.30 |
| Trump tries to fire Warsh by December 31, 2027? | 1.71 | -4.00 | -2.29 |
| Will Trump veto the chip export bill? | 12.16 | -13.08 | -0.91 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.06 | 0.00 | 0.06 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 1.27 | 0.00 | 1.27 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 1.27 | 0.00 | 1.27 |
| Will Doumbe win by KO/TKO/DQ? | 1.33 | 0.00 | 1.33 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.36 | 0.00 | 1.36 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 1.52 | 0.00 | 1.52 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 2.80 | 0.00 | 2.80 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |