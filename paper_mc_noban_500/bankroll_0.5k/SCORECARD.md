# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 17 (15.0 h of data).
- **Reward:** $84.38 (pessimistic $41.97, optimistic $104.69).
- **Fill PnL** (marked to mid): $-3.73 on 46 fills, $948 traded.
- **Net:** $80.64, pessimistic $38.23. That is about $129 per day (pessimistic $61).
- **Hours with a positive net:** 12 of 17.

- **Open inventory now:** $197.14 across 4 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $76.21, pessimistic $33.80. Inventory at liquidation $192.71 against $197.14 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +16.13% (pessimistic +7.65%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $700 of bids.

## Last 24 hours replayed
- **Hours replayed:** 17 (15.0 h of data).
- **Reward:** $84.38 (pessimistic $41.97, optimistic $104.69).
- **Fill PnL** (marked to mid): $-3.73 on 46 fills, $948 traded.
- **Net:** $80.64, pessimistic $38.23. That is about $129 per day (pessimistic $61).
- **Hours with a positive net:** 12 of 17.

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
| 20261224/04 | 5 | 0 | 5.24 | 3.08 | 8.31 | 5.75 | +nan | 172 |
| 20261224/05 | 6 | 9 | 6.49 | 13.60 | 20.10 | 16.79 | -2.41 | 163 |
| 20261224/06 | 6 | 6 | 6.17 | -6.80 | -0.63 | -3.98 | -0.87 | 197 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Trump tries to fire Warsh by December 31, 2027? | 1.71 | -4.00 | -2.29 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 6.90 | -7.85 | -0.95 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.04 | 0.00 | 0.04 |
| Will Jean-Luc Mélenchon win the most votes in the first round of the 2027 French | 0.06 | 0.00 | 0.06 |
| Will Eurozone annual GDP growth in 2026 be between 1.0% and 2.0%? | 0.06 | 0.00 | 0.06 |
| Will PPI YoY be 5.2% or less in December? | 0.38 | 0.00 | 0.38 |
| DOJ criminally charges NVIDIA by December 31, 2027? | 0.67 | 0.00 | 0.67 |
| O/U 5.5 Rounds | 1.01 | 0.00 | 1.01 |
| Will Doumbe win by KO/TKO/DQ? | 1.33 | 0.00 | 1.33 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 1.36 | 0.00 | 1.36 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 1.43 | 0.00 | 1.43 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.01 | 0.00 | 5.01 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 16.98 | -0.40 | 16.58 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 21.14 | -3.12 | 18.02 |
| Will Trump veto the chip export bill? | 20.36 | 11.64 | 32.00 |