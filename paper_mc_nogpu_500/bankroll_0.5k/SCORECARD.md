# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 104 (90.0 h of data).
- **Reward:** $266.41 (pessimistic $117.22, optimistic $362.19).
- **Fill PnL** (marked to mid): $-52.00 on 657 fills, $12,767 traded.
- **Net:** $214.41, pessimistic $65.22. That is about $57 per day (pessimistic $17).
- **Hours with a positive net:** 64 of 104.

- **Open inventory now:** $188.11 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $206.36, pessimistic $57.17. Inventory at liquidation $180.06 against $188.11 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +42.88% (pessimistic +13.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $46.33 (pessimistic $19.11, optimistic $63.93).
- **Fill PnL** (marked to mid): $-17.80 on 233 fills, $4,275 traded.
- **Net:** $28.53, pessimistic $1.31. That is about $33 per day (pessimistic $2).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/23 | 7 | 11 | 2.70 | 8.90 | 11.60 | 9.85 | -0.27 | 80 |
| 20261226/00 | 10 | 25 | 3.23 | 8.44 | 11.67 | 9.57 | -2.82 | 194 |
| 20261226/01 | 7 | 36 | 4.61 | 10.05 | 14.67 | 11.89 | +0.22 | 108 |
| 20261226/02 | 8 | 9 | 4.11 | 1.21 | 5.32 | 2.94 | -0.34 | 131 |
| 20261226/03 | 8 | 1 | 2.43 | -4.44 | -2.01 | -3.48 | -1.50 | 177 |
| 20261226/04 | 9 | 1 | 1.39 | -0.41 | 0.98 | 0.04 | -0.55 | 208 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 5.19 | -45.11 | -39.92 |
| O/U 5.5 Rounds | 3.73 | -13.20 | -9.46 |
| Will PPI YoY be 5.2% or less in December? | 2.74 | -12.00 | -9.26 |
| McEntee's Republican nomination odds dip to 5% by March 31? | 14.08 | -21.08 | -7.00 |
| McEntee's Republican nomination odds hit 12% by March 31? | 5.29 | -11.40 | -6.11 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 5.63 | -10.13 | -4.50 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 2.07 | -5.02 | -2.94 |
| Will India’s Unemployment Rate increase in December? | 2.76 | -5.50 | -2.74 |
| Cuba leader Miguel Diaz-Canel in US custody by March 31, 2027? | 11.98 | -0.56 | 11.42 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 16.23 | 0.09 | 16.32 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 20.72 | -3.12 | 17.61 |
| Will Trump veto the chip export bill? | 21.87 | 3.07 | 24.94 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 17.22 | 8.81 | 26.03 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 12.38 | 19.24 | 31.62 |
| US strike on Cuba by December 31? | 25.34 | 19.61 | 44.95 |
| O/U 7.5 Rounds | 8.30 | 83.21 | 91.50 |