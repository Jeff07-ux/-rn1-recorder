# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 173 (149.2 h of data).
- **Reward:** $313.80 (pessimistic $130.43, optimistic $456.93).
- **Fill PnL** (marked to mid): $-144.02 on 908 fills, $16,936 traded.
- **Net:** $169.78, pessimistic $-13.59. That is about $27 per day (pessimistic $-2).
- **Hours with a positive net:** 107 of 173.

- **Open inventory now:** $151.90 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $167.34, pessimistic $-16.03. Inventory at liquidation $149.46 against $151.90 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +33.96% (pessimistic -2.72%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $38.14 (pessimistic $14.88, optimistic $56.21).
- **Fill PnL** (marked to mid): $5.40 on 166 fills, $2,893 traded.
- **Net:** $43.54, pessimistic $20.27. That is about $50 per day (pessimistic $23).
- **Hours with a positive net:** 18 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261226/15 | 12 | 0 | 0.39 | -0.10 | 0.29 | 0.04 | +nan | 180 |
| 20261226/15 | 11 | 8 | 1.52 | 0.53 | 2.05 | 1.17 | -1.31 | 207 |
| 20261226/16 | 13 | 9 | 1.63 | 14.11 | 15.74 | 14.70 | -2.12 | 185 |
| 20261226/17 | 14 | 4 | 2.38 | 0.51 | 2.89 | 1.45 | -1.78 | 225 |
| 20261226/18 | 12 | 23 | 1.75 | -7.89 | -6.14 | -7.21 | -0.79 | 225 |
| 20261226/19 | 11 | 22 | 2.88 | 6.02 | 8.91 | 7.28 | +0.28 | 251 |
| 20261226/20 | 12 | 0 | 0.73 | -6.13 | -5.40 | -5.87 | +nan | 245 |
| 20261226/23 | 13 | 8 | 1.57 | 3.56 | 5.13 | 4.09 | +0.27 | 313 |
| 20261227/00 | 13 | 9 | 1.56 | -0.76 | 0.80 | -0.25 | -0.24 | 129 |
| 20261227/01 | 13 | 0 | 1.09 | -0.29 | 0.80 | 0.06 | +nan | 129 |
| 20261227/02 | 12 | 1 | 1.26 | -2.45 | -1.19 | -1.95 | -1.75 | 139 |
| 20261227/03 | 11 | 5 | 2.54 | 1.72 | 4.26 | 2.79 | -0.40 | 164 |
| 20261227/04 | 12 | 6 | 0.54 | -11.79 | -11.25 | -11.59 | -2.54 | 150 |
| 20261227/04 | 12 | 0 | 0.70 | 2.68 | 3.38 | 2.94 | +nan | 152 |
| 20261227/05 | 10 | 10 | 2.71 | 5.01 | 7.71 | 6.07 | +1.22 | 183 |
| 20261227/06 | 11 | 4 | 1.62 | 1.89 | 3.51 | 2.49 | +2.35 | 158 |
| 20261227/07 | 12 | 1 | 2.24 | -1.16 | 1.08 | -0.13 | +0.50 | 153 |
| 20261227/08 | 12 | 0 | 0.81 | -1.04 | -0.24 | -0.74 | +nan | 152 |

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
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 13.92 | -4.11 | 9.81 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 25.85 | -15.02 | 10.83 |
| US strike on Cuba by December 31? | 12.37 | 5.11 | 17.48 |
| Will 4 Jensen Huang affairs be reported by December 31? | 13.20 | 6.46 | 19.66 |
| O/U 7.5 Rounds | 18.13 | 3.38 | 21.51 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 8.89 | 22.11 | 31.00 |
| Will Trump veto the chip export bill? | 22.41 | 21.27 | 43.68 |
| Will Spider-Man die in Avengers: Doomsday? | 18.07 | 62.15 | 80.21 |