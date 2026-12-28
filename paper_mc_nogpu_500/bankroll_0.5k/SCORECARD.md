# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 110 (95.0 h of data).
- **Reward:** $294.86 (pessimistic $122.94, optimistic $381.59).
- **Fill PnL** (marked to mid): $-42.53 on 695 fills, $13,537 traded.
- **Net:** $252.32, pessimistic $80.41. That is about $64 per day (pessimistic $20).
- **Hours with a positive net:** 68 of 110.

- **Open inventory now:** $184.62 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $248.38, pessimistic $76.47. Inventory at liquidation $180.68 against $184.62 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +50.46% (pessimistic +16.08%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $67.12 (pessimistic $22.00, optimistic $71.28).
- **Fill PnL** (marked to mid): $-4.04 on 253 fills, $4,434 traded.
- **Net:** $63.08, pessimistic $17.96. That is about $75 per day (pessimistic $21).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/04 | 9 | 11 | 2.73 | -7.38 | -4.65 | -6.25 | -1.48 | 192 |
| 20261226/05 | 10 | 14 | 3.79 | -1.35 | 2.45 | 0.24 | -1.44 | 152 |
| 20261226/06 | 10 | 4 | 3.57 | 1.89 | 5.46 | 3.38 | +0.64 | 174 |
| 20261226/07 | 9 | 21 | 3.74 | -1.20 | 2.54 | 0.34 | -0.34 | 227 |
| 20261226/08 | 9 | 10 | 4.05 | -4.69 | -0.64 | -3.04 | -0.33 | 209 |
| 20261226/09 | 7 | 8 | 2.92 | 7.09 | 10.01 | 8.18 | -0.11 | 156 |
| 20261226/09 | 8 | 6 | 0.64 | 1.43 | 2.07 | 1.66 | +0.46 | 256 |
| 20261226/10 | 7 | 0 | 1.68 | -7.40 | -5.72 | -6.69 | +nan | 174 |
| 20261226/11 | 9 | 4 | 1.88 | 4.16 | 6.04 | 4.84 | +0.80 | 159 |
| 20261226/12 | 9 | 1 | 2.10 | -2.32 | -0.22 | -1.48 | +0.00 | 161 |
| 20261226/13 | 8 | 36 | 5.17 | 7.28 | 12.45 | 9.40 | -1.61 | 145 |
| 20261226/14 | 7 | 12 | 3.55 | 0.36 | 3.91 | 1.65 | +0.34 | 181 |
| 20261226/15 | 9 | 0 | 0.54 | -5.08 | -4.55 | -4.91 | +nan | 176 |
| 20261226/15 | 9 | 8 | 2.28 | -3.48 | -1.20 | -2.54 | -1.16 | 185 |
| 20261226/16 | 10 | 10 | 2.31 | 13.08 | 15.39 | 14.11 | -1.72 | 194 |
| 20261226/17 | 10 | 3 | 3.11 | 3.99 | 7.10 | 5.37 | -0.40 | 144 |
| 20261226/18 | 9 | 6 | 1.50 | 0.19 | 1.69 | 0.72 | -0.10 | 182 |
| 20261226/19 | 9 | 26 | 1.96 | 3.69 | 5.65 | 4.58 | -0.40 | 224 |
| 20261226/20 | 8 | 1 | 0.65 | -4.09 | -3.44 | -3.83 | +1.00 | 222 |
| 20261226/23 | 9 | 4 | 1.03 | -5.19 | -4.16 | -4.85 | -0.01 | 271 |
| 20261227/00 | 10 | 2 | 1.64 | 2.30 | 3.94 | 2.91 | -2.50 | 155 |
| 20261227/01 | 10 | 1 | 1.17 | -1.62 | -0.46 | -1.21 | -0.45 | 186 |
| 20261227/02 | 9 | 8 | 1.86 | 7.95 | 9.81 | 8.68 | +0.74 | 153 |
| 20261227/03 | 9 | 2 | 1.30 | -3.64 | -2.34 | -3.15 | -2.07 | 165 |
| 20261227/04 | 11 | 0 | 0.34 | -6.28 | -5.94 | -6.14 | +nan | 133 |
| 20261227/04 | 11 | 0 | 0.79 | 0.01 | 0.81 | 0.32 | +nan | 133 |
| 20261227/05 | 9 | 0 | 0.95 | -0.07 | 0.88 | 0.31 | +nan | 133 |
| 20261227/06 | 11 | 5 | 1.15 | -1.53 | -0.39 | -1.07 | -0.26 | 204 |
| 20261227/07 | 11 | 1 | 0.84 | -0.30 | 0.54 | 0.00 | -0.90 | 232 |
| 20261227/08 | 11 | 2 | 1.60 | -3.14 | -1.54 | -2.60 | -2.00 | 230 |
| 20261227/09 | 9 | 1 | 0.88 | -0.40 | 0.48 | -0.09 | +0.30 | 234 |
| 20261227/09 | 9 | 0 | 0.05 | -0.47 | -0.41 | -0.45 | +nan | 234 |
| 20261227/10 | 11 | 6 | 1.19 | -1.96 | -0.77 | -1.51 | -1.19 | 242 |
| 20261227/11 | 11 | 7 | 1.54 | 1.96 | 3.50 | 2.45 | -0.65 | 161 |
| 20261227/12 | 12 | 7 | 1.74 | 9.73 | 11.46 | 10.43 | +1.26 | 161 |
| 20261227/13 | 12 | 36 | 4.44 | -5.89 | -1.44 | -4.10 | +0.46 | 230 |
| 20261227/14 | 12 | 38 | 5.19 | 2.37 | 7.56 | 4.46 | -0.20 | 226 |
| 20261227/15 | 12 | 2 | 3.64 | 14.27 | 17.90 | 16.01 | +2.04 | 205 |
| 20261227/15 | 13 | 32 | 4.30 | -22.83 | -18.53 | -20.98 | -0.11 | 197 |
| 20261227/16 | 11 | 44 | 6.71 | 4.85 | 11.56 | 8.29 | -0.04 | 205 |
| 20261227/17 | 11 | 11 | 0.46 | 4.99 | 5.46 | 5.16 | -1.27 | 197 |
| 20261227/18 | 11 | 23 | 2.86 | -8.82 | -5.96 | -7.74 | -0.52 | 188 |
| 20261227/19 | 10 | 10 | 24.34 | -0.88 | 23.47 | 3.46 | -1.20 | 185 |
| 20261227/20 | 12 | 10 | 0.63 | 10.13 | 10.76 | 10.32 | -2.25 | 221 |
| 20261227/20 | 10 | 1 | 0.40 | 1.17 | 1.57 | 1.33 | +0.50 | 222 |
| 20261227/21 | 10 | 7 | 1.91 | 1.99 | 3.89 | 2.60 | +1.10 | 179 |
| 20261227/22 | 12 | 4 | 0.58 | -0.60 | -0.02 | -0.40 | +0.50 | 189 |
| 20261227/23 | 12 | 6 | 0.59 | -2.34 | -1.75 | -2.12 | -2.00 | 185 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 5.19 | -45.11 | -39.92 |
| McEntee's Republican nomination odds dip to 5% by March 31? | 14.49 | -29.58 | -15.09 |
| O/U 5.5 Rounds | 3.73 | -13.20 | -9.46 |
| Will PPI YoY be 5.2% or less in December? | 2.74 | -12.00 | -9.26 |
| McEntee's Republican nomination odds hit 12% by March 31? | 5.29 | -11.40 | -6.11 |
| Will India’s Unemployment Rate increase in December? | 2.76 | -5.50 | -2.74 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 2.46 | -5.02 | -2.55 |
| Trump tries to fire Warsh by December 31, 2027? | 1.78 | -4.00 | -2.22 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 16.23 | 0.09 | 16.32 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 20.72 | -3.12 | 17.61 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 28.99 | -6.06 | 22.94 |
| Will Trump veto the chip export bill? | 21.87 | 3.07 | 24.94 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 17.22 | 8.81 | 26.03 |
| US strike on Cuba by December 31? | 26.31 | 19.72 | 46.03 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 14.61 | 31.78 | 46.39 |
| O/U 7.5 Rounds | 8.30 | 83.21 | 91.50 |