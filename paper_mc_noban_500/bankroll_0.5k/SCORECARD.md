# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 14 (12.1 h of data).
- **Reward:** $66.47 (pessimistic $33.29, optimistic $81.52).
- **Fill PnL** (marked to mid): $-13.61 on 31 fills, $627 traded.
- **Net:** $52.86, pessimistic $19.67. That is about $105 per day (pessimistic $39).
- **Hours with a positive net:** 10 of 14.

- **Open inventory now:** $168.86 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $44.93, pessimistic $11.74. Inventory at liquidation $160.93 against $168.86 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +10.57% (pessimistic +3.93%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 5 markets with about $600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 14 (12.1 h of data).
- **Reward:** $66.47 (pessimistic $33.29, optimistic $81.52).
- **Fill PnL** (marked to mid): $-13.61 on 31 fills, $627 traded.
- **Net:** $52.86, pessimistic $19.67. That is about $105 per day (pessimistic $39).
- **Hours with a positive net:** 10 of 14.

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
| 20261223/23 | 4 | 4 | 3.59 | 22.42 | 26.01 | 24.42 | -1.94 | 140 |
| 20261224/00 | 3 | 1 | 6.27 | -2.15 | 4.11 | 1.55 | -4.00 | 145 |
| 20261224/01 | 4 | 0 | 3.45 | 3.32 | 6.77 | 4.96 | +nan | 148 |
| 20261224/01 | 5 | 0 | 3.88 | -1.83 | 2.05 | -0.16 | +nan | 147 |
| 20261224/02 | 5 | 5 | 6.08 | -6.08 | 0.00 | -2.87 | -2.86 | 168 |
| 20261224/03 | 5 | 0 | 4.87 | 0.79 | 5.66 | 3.00 | +nan | 169 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Trump tries to fire Warsh by December 31, 2027? | 1.71 | -4.00 | -2.29 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.06 | 0.00 | 0.06 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Will PPI YoY be 5.2% or less in December? | 0.38 | 0.00 | 0.38 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will the median home value in Miami be between $830,000 and $851,000 on December | 1.27 | 0.00 | 1.27 |
| Will Doumbe win by KO/TKO/DQ? | 1.33 | 0.00 | 1.33 |
| Will Doumbe win by KO/TKO/DQ? | 1.33 | 0.00 | 1.33 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.36 | 0.00 | 1.36 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 2.35 | 0.00 | 2.35 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 4.45 | -0.02 | 4.43 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 10.89 | 0.20 | 11.09 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 18.84 | -6.88 | 11.97 |
| Will Trump veto the chip export bill? | 17.43 | -2.92 | 14.51 |