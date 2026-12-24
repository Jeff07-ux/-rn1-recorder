# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 13 (11.1 h of data).
- **Reward:** $61.04 (pessimistic $31.28, optimistic $73.59).
- **Fill PnL** (marked to mid): $-38.00 on 42 fills, $578 traded.
- **Net:** $23.04, pessimistic $-6.72. That is about $50 per day (pessimistic $-15).
- **Hours with a positive net:** 7 of 13.

- **Open inventory now:** $200.58 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-4.42, pessimistic $-34.18. Inventory at liquidation $173.12 against $200.58 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +4.61% (pessimistic -1.34%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 13 (11.1 h of data).
- **Reward:** $61.04 (pessimistic $31.28, optimistic $73.59).
- **Fill PnL** (marked to mid): $-38.00 on 42 fills, $578 traded.
- **Net:** $23.04, pessimistic $-6.72. That is about $50 per day (pessimistic $-15).
- **Hours with a positive net:** 7 of 13.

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
| 20261223/22 | 5 | 7 | 7.15 | -3.45 | 3.70 | -0.45 | -1.04 | 86 |
| 20261223/23 | 5 | 1 | 4.86 | 24.45 | 29.31 | 27.07 | -5.00 | 79 |
| 20261224/00 | 5 | 5 | 8.60 | -15.08 | -6.48 | -10.28 | -3.65 | 101 |
| 20261224/01 | 4 | 0 | 2.32 | 6.32 | 8.65 | 7.45 | +nan | 107 |
| 20261224/01 | 5 | 2 | 2.77 | -6.68 | -3.92 | -5.51 | -4.00 | 152 |
| 20261224/02 | 5 | 5 | 4.74 | -23.11 | -18.37 | -20.56 | -4.21 | 201 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will PPI YoY be 5.2% or less in December? | 2.06 | -12.00 | -9.94 |
| Will India’s Unemployment Rate increase in December? | 2.76 | -5.50 | -2.74 |
| Trump tries to fire Warsh by December 31, 2027? | 1.78 | -4.00 | -2.22 |
| O/U 7.5 Rounds | 2.76 | -4.09 | -1.33 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.06 | 0.00 | 0.06 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Trump tries to fire Warsh by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| Cuba leader Miguel Diaz-Canel in US custody by June 30, 2027? | 0.51 | 0.00 | 0.51 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.36 | 0.00 | 1.36 |
| O/U 5.5 Rounds | 1.60 | 0.00 | 1.60 |
| Will Doumbe win by KO/TKO/DQ? | 1.71 | 0.00 | 1.71 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 3.01 | 0.00 | 3.01 |
| Will Trump veto the chip export bill? | 16.98 | -13.19 | 3.79 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 9.76 | 0.00 | 9.76 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.10 | 2.11 | 12.21 |