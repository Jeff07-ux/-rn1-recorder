# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 155 (133.5 h of data).
- **Reward:** $285.90 (pessimistic $119.52, optimistic $417.43).
- **Fill PnL** (marked to mid): $-148.46 on 798 fills, $15,308 traded.
- **Net:** $137.44, pessimistic $-28.93. That is about $25 per day (pessimistic $-5).
- **Hours with a positive net:** 94 of 155.

- **Open inventory now:** $179.62 across 11 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $129.40, pessimistic $-36.97. Inventory at liquidation $171.58 against $179.62 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +27.49% (pessimistic -5.79%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,400 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $45.94 (pessimistic $17.82, optimistic $71.82).
- **Fill PnL** (marked to mid): $-19.74 on 196 fills, $3,824 traded.
- **Net:** $26.20, pessimistic $-1.92. That is about $30 per day (pessimistic $-2).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261224/18 | 11 | 9 | 2.76 | 0.38 | 3.14 | 1.48 | +0.02 | 198 |
| 20261224/19 | 8 | 0 | 1.59 | 2.22 | 3.80 | 2.83 | +nan | 201 |
| 20261224/20 | 9 | 0 | 1.04 | -1.29 | -0.26 | -0.89 | +nan | 199 |
| 20261224/21 | 10 | 1 | 1.43 | 0.82 | 2.25 | 1.38 | -0.00 | 252 |
| 20261224/21 | 10 | 0 | 0.39 | -0.94 | -0.56 | -0.75 | +nan | 251 |
| 20261224/22 | 11 | 14 | 0.81 | -36.78 | -35.98 | -36.45 | -3.66 | 210 |
| 20261224/23 | 10 | 7 | 1.56 | -7.53 | -5.97 | -6.96 | -1.44 | 233 |
| 20261225/00 | 9 | 0 | 1.29 | 8.35 | 9.64 | 8.81 | +nan | 241 |
| 20261225/01 | 8 | 1 | 1.06 | 0.65 | 1.71 | 1.03 | -1.40 | 224 |
| 20261225/02 | 10 | 14 | 1.95 | -10.94 | -8.99 | -10.15 | -4.11 | 270 |
| 20261225/03 | 9 | 0 | 0.86 | -0.12 | 0.73 | 0.27 | +nan | 270 |
| 20261225/03 | 10 | 4 | 1.60 | 1.61 | 3.21 | 2.23 | -1.04 | 258 |
| 20261225/04 | 10 | 5 | 1.25 | -2.09 | -0.83 | -1.57 | -2.05 | 248 |
| 20261225/05 | 10 | 11 | 2.11 | -5.01 | -2.90 | -4.08 | -3.25 | 238 |
| 20261225/06 | 10 | 5 | 2.32 | 2.62 | 4.94 | 3.54 | -2.04 | 201 |
| 20261225/07 | 11 | 12 | 4.57 | 0.23 | 4.80 | 2.12 | -1.15 | 227 |
| 20261225/08 | 10 | 0 | 2.62 | -10.00 | -7.38 | -9.08 | +nan | 217 |
| 20261225/08 | 8 | 0 | 1.08 | -1.00 | 0.08 | -0.61 | +nan | 216 |
| 20261225/09 | 10 | 4 | 2.30 | -11.69 | -9.39 | -10.89 | -0.47 | 200 |
| 20261225/10 | 11 | 7 | 2.03 | 9.21 | 11.23 | 10.04 | -2.72 | 181 |
| 20261225/11 | 10 | 5 | 2.11 | 6.19 | 8.30 | 6.94 | -2.45 | 212 |
| 20261225/12 | 9 | 7 | 1.64 | -2.76 | -1.12 | -2.16 | -4.91 | 236 |
| 20261225/13 | 8 | 0 | 1.17 | 1.59 | 2.77 | 2.00 | +nan | 238 |
| 20261225/17 | 8 | 0 | 0.60 | -4.73 | -4.13 | -4.55 | +nan | 233 |
| 20261225/18 | 10 | 1 | 1.68 | 0.72 | 2.40 | 1.37 | -3.00 | 268 |
| 20261225/19 | 10 | 6 | 2.40 | -1.63 | 0.76 | -0.74 | -1.63 | 240 |
| 20261225/20 | 10 | 4 | 1.38 | 1.78 | 3.15 | 2.25 | -0.62 | 168 |
| 20261225/21 | 11 | 3 | 0.81 | 0.67 | 1.48 | 0.97 | +0.50 | 160 |
| 20261225/22 | 11 | 9 | 1.14 | -6.23 | -5.09 | -5.82 | -3.00 | 152 |
| 20261225/22 | 9 | 0 | 0.31 | -0.28 | 0.03 | -0.15 | +nan | 151 |
| 20261225/23 | 10 | 5 | 1.51 | 1.28 | 2.79 | 1.79 | -0.15 | 154 |
| 20261226/00 | 11 | 6 | 1.36 | -5.58 | -4.21 | -5.01 | -5.29 | 264 |
| 20261226/01 | 11 | 33 | 3.63 | 1.43 | 5.05 | 2.82 | +0.26 | 139 |
| 20261226/02 | 12 | 9 | 2.36 | 1.34 | 3.70 | 2.32 | -0.34 | 180 |
| 20261226/03 | 11 | 0 | 1.79 | -0.81 | 0.98 | -0.13 | +nan | 180 |
| 20261226/04 | 13 | 4 | 0.88 | 0.01 | 0.89 | 0.37 | -5.01 | 167 |
| 20261226/04 | 12 | 4 | 1.18 | -7.27 | -6.08 | -6.80 | -3.75 | 166 |
| 20261226/05 | 12 | 7 | 3.18 | 0.70 | 3.89 | 2.02 | -1.31 | 173 |
| 20261226/06 | 13 | 4 | 2.69 | 1.43 | 4.13 | 2.53 | +0.59 | 155 |
| 20261226/07 | 13 | 24 | 4.05 | -6.83 | -2.78 | -5.22 | -0.72 | 214 |
| 20261226/08 | 12 | 15 | 3.33 | -3.95 | -0.62 | -2.67 | -0.05 | 193 |
| 20261226/09 | 11 | 6 | 2.02 | 2.52 | 4.54 | 3.25 | -0.24 | 192 |
| 20261226/09 | 12 | 4 | 0.72 | 1.91 | 2.63 | 2.21 | +0.78 | 192 |
| 20261226/10 | 11 | 0 | 1.80 | -0.73 | 1.08 | 0.02 | +nan | 159 |
| 20261226/11 | 12 | 5 | 1.49 | 2.51 | 4.00 | 3.11 | -0.34 | 112 |
| 20261226/12 | 12 | 3 | 1.52 | -4.42 | -2.90 | -3.81 | -3.00 | 191 |
| 20261226/13 | 11 | 33 | 2.53 | 1.03 | 3.56 | 1.97 | -1.26 | 123 |
| 20261226/14 | 11 | 11 | 2.17 | 0.65 | 2.82 | 1.43 | +0.35 | 180 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Paul win by KO/TKO/DQ? | 5.26 | -29.11 | -23.85 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.55 | -26.27 | -20.72 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 8.35 | -23.92 | -15.57 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | -15.60 | -13.57 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -14.20 | -13.45 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 2.19 | -10.18 | -7.99 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.01 | -15.24 | -6.23 |
| Trump tries to fire Warsh by December 31, 2027? | 0.55 | -4.00 | -3.45 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.24 | 3.11 | 7.35 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 6.53 | 1.59 | 8.11 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 22.03 | -13.53 | 8.50 |
| US strike on Cuba by December 31? | 7.97 | 5.19 | 13.16 |
| Will 4 Jensen Huang affairs be reported by December 31? | 12.54 | 8.29 | 20.83 |
| O/U 7.5 Rounds | 18.13 | 3.38 | 21.51 |
| Will Trump veto the chip export bill? | 22.41 | 21.27 | 43.68 |
| Will Spider-Man die in Avengers: Doomsday? | 18.07 | 62.15 | 80.21 |