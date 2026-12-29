# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 231 (199.1 h of data).
- **Reward:** $472.88 (pessimistic $188.93, optimistic $661.95).
- **Fill PnL** (marked to mid): $-173.75 on 1,332 fills, $24,896 traded.
- **Net:** $299.13, pessimistic $15.18. That is about $36 per day (pessimistic $2).
- **Hours with a positive net:** 142 of 231.

- **Open inventory now:** $140.39 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $295.37, pessimistic $11.42. Inventory at liquidation $136.63 against $140.39 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +59.83% (pessimistic +3.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $56.31 (pessimistic $22.32, optimistic $86.03).
- **Fill PnL** (marked to mid): $-26.80 on 87 fills, $1,820 traded.
- **Net:** $29.52, pessimistic $-4.48. That is about $34 per day (pessimistic $-5).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/16 | 12 | 24 | 6.22 | 13.47 | 19.69 | 16.30 | -0.73 | 183 |
| 20261227/17 | 13 | 21 | 8.45 | 17.38 | 25.83 | 21.92 | -0.25 | 106 |
| 20261227/18 | 12 | 40 | 6.32 | -15.80 | -9.48 | -13.18 | +0.12 | 72 |
| 20261227/19 | 11 | 11 | 23.41 | -2.66 | 20.75 | 1.13 | -1.17 | 47 |
| 20261227/20 | 13 | 16 | 1.88 | 6.78 | 8.66 | 7.38 | -1.39 | 147 |
| 20261227/20 | 11 | 2 | 0.63 | 1.39 | 2.01 | 1.63 | +0.79 | 163 |
| 20261227/21 | 12 | 11 | 1.65 | -4.52 | -2.87 | -3.92 | -2.43 | 83 |
| 20261227/22 | 15 | 8 | 2.10 | -4.76 | -2.66 | -4.16 | -0.57 | 182 |
| 20261227/23 | 13 | 10 | 1.79 | 5.09 | 6.88 | 5.79 | -1.68 | 186 |
| 20261228/00 | 11 | 13 | 1.16 | -3.45 | -2.29 | -3.03 | +0.04 | 103 |
| 20261228/01 | 11 | 12 | 3.37 | 1.33 | 4.70 | 2.60 | +0.92 | 164 |
| 20261228/02 | 12 | 2 | 0.78 | -0.53 | 0.25 | -0.25 | -0.50 | 130 |
| 20261228/08 | 10 | 19 | 2.56 | -5.49 | -2.93 | -4.66 | -1.89 | 152 |
| 20261228/09 | 11 | 15 | 3.80 | -7.56 | -3.76 | -5.98 | +0.09 | 229 |
| 20261228/10 | 11 | 9 | 2.51 | 19.36 | 21.86 | 20.25 | +1.21 | 255 |
| 20261228/11 | 13 | 24 | 3.92 | -10.30 | -6.38 | -8.77 | -0.91 | 173 |
| 20261228/12 | 11 | 2 | 2.18 | 0.93 | 3.10 | 1.73 | -0.29 | 115 |
| 20261228/13 | 12 | 4 | 1.46 | -7.28 | -5.82 | -6.79 | -3.19 | 155 |
| 20261228/13 | 13 | 1 | 0.32 | 0.91 | 1.23 | 1.03 | +0.50 | 148 |
| 20261228/14 | 13 | 0 | 1.07 | -2.76 | -1.68 | -2.33 | +nan | 115 |
| 20261228/15 | 13 | 5 | 1.12 | -5.24 | -4.12 | -4.81 | +0.05 | 119 |
| 20261228/16 | 13 | 8 | 1.42 | -3.87 | -2.45 | -3.26 | -2.51 | 161 |
| 20261228/17 | 13 | 5 | 4.11 | -3.29 | 0.82 | -1.62 | -2.37 | 106 |
| 20261228/18 | 14 | 1 | 4.70 | 7.76 | 12.47 | 9.64 | -0.05 | 115 |
| 20261228/19 | 12 | 0 | 0.49 | -1.11 | -0.63 | -0.92 | +nan | 114 |
| 20261228/19 | 12 | 11 | 5.57 | -4.42 | 1.16 | -1.86 | -0.95 | 168 |
| 20261228/20 | 12 | 1 | 3.27 | -3.07 | 0.20 | -1.66 | -0.50 | 199 |
| 20261228/21 | 13 | 1 | 3.51 | -4.93 | -1.41 | -3.37 | -1.00 | 200 |
| 20261228/22 | 11 | 4 | 3.39 | -0.01 | 3.38 | 1.44 | -0.63 | 206 |
| 20261228/23 | 11 | 5 | 5.20 | 1.82 | 7.02 | 4.14 | -2.00 | 225 |
| 20261229/00 | 11 | 7 | 1.40 | -0.13 | 1.27 | 0.38 | +0.53 | 306 |
| 20261229/00 | 11 | 1 | 0.62 | 3.75 | 4.37 | 3.98 | -0.00 | 300 |
| 20261229/01 | 10 | 1 | 0.91 | -0.74 | 0.17 | -0.40 | -5.50 | 167 |
| 20261229/02 | 11 | 2 | 1.15 | -1.09 | 0.05 | -0.67 | -1.50 | 171 |
| 20261229/03 | 12 | 1 | 2.00 | -1.74 | 0.26 | -1.00 | -1.00 | 164 |
| 20261229/04 | 13 | 11 | 9.00 | 2.54 | 11.54 | 5.88 | +0.15 | 217 |
| 20261229/05 | 12 | 10 | 6.26 | -11.54 | -5.29 | -9.21 | +0.20 | 308 |
| 20261229/05 | 12 | 0 | 0.13 | 0.00 | 0.13 | 0.05 | +nan | 308 |
| 20261229/06 | 12 | 10 | 1.67 | 0.18 | 1.85 | 0.76 | +0.28 | 259 |
| 20261229/07 | 11 | 6 | 3.31 | 1.33 | 4.64 | 2.39 | +0.26 | 105 |
| 20261229/08 | 12 | 0 | 2.21 | -0.29 | 1.92 | 0.58 | +nan | 104 |
| 20261229/09 | 13 | 4 | 0.93 | -0.94 | -0.00 | -0.64 | -2.01 | 134 |
| 20261229/10 | 14 | 1 | 1.00 | -0.79 | 0.21 | -0.41 | +2.00 | 133 |
| 20261229/11 | 14 | 1 | 0.63 | -0.63 | -0.00 | -0.39 | -1.00 | 145 |
| 20261229/18 | 11 | 5 | 0.61 | -1.58 | -0.96 | -1.40 | +0.80 | 184 |
| 20261229/19 | 12 | 3 | 1.02 | -1.27 | -0.25 | -0.87 | +0.48 | 119 |
| 20261229/20 | 11 | 0 | 0.86 | 1.15 | 2.00 | 1.54 | +nan | 120 |
| 20261229/21 | 11 | 2 | 1.18 | -3.28 | -2.10 | -2.83 | -4.00 | 140 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Paul win by KO/TKO/DQ? | 5.26 | -29.11 | -23.85 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.55 | -26.27 | -20.72 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 8.35 | -23.92 | -15.57 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | -15.60 | -13.57 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -14.20 | -13.45 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 15.72 | -27.91 | -12.19 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 2.19 | -10.18 | -7.99 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.01 | -15.24 | -6.23 |
| O/U 7.5 Rounds | 18.13 | 3.38 | 21.51 |
| Will 4 Jensen Huang affairs be reported by December 31? | 16.72 | 8.00 | 24.72 |
| US strike on Cuba by December 31? | 16.80 | 8.20 | 24.99 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 18.42 | 6.84 | 25.26 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 27.28 | 2.32 | 29.60 |
| Will Trump veto the chip export bill? | 22.41 | 21.27 | 43.68 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.35 | 30.73 | 46.08 |
| Will Spider-Man die in Avengers: Doomsday? | 18.07 | 62.15 | 80.21 |