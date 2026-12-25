# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 135 (116.3 h of data).
- **Reward:** $246.22 (pessimistic $104.03, optimistic $354.83).
- **Fill PnL** (marked to mid): $-127.19 on 616 fills, $11,619 traded.
- **Net:** $119.03, pessimistic $-23.16. That is about $25 per day (pessimistic $-5).
- **Hours with a positive net:** 80 of 135.

- **Open inventory now:** $159.98 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $115.82, pessimistic $-26.37. Inventory at liquidation $156.77 against $159.98 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +23.81% (pessimistic -4.63%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $39.58 (pessimistic $15.21, optimistic $58.16).
- **Fill PnL** (marked to mid): $-61.62 on 110 fills, $2,003 traded.
- **Net:** $-22.05, pessimistic $-46.41. That is about $-25 per day (pessimistic $-53).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/21 | 10 | 1 | 2.41 | -3.80 | -1.39 | -2.91 | +0.50 | 196 |
| 20261223/22 | 10 | 5 | 1.97 | -0.18 | 1.80 | 0.59 | -1.18 | 202 |
| 20261223/23 | 9 | 7 | 2.60 | 19.39 | 21.99 | 20.51 | -2.20 | 221 |
| 20261224/00 | 8 | 5 | 3.26 | -9.10 | -5.84 | -7.61 | -2.26 | 205 |
| 20261224/01 | 9 | 1 | 1.71 | 4.05 | 5.76 | 4.77 | +0.50 | 242 |
| 20261224/01 | 8 | 0 | 1.31 | -0.46 | 0.85 | 0.09 | +nan | 241 |
| 20261224/02 | 8 | 9 | 1.70 | -11.23 | -9.53 | -10.51 | -1.53 | 241 |
| 20261224/03 | 9 | 0 | 2.38 | 2.43 | 4.81 | 3.34 | +nan | 243 |
| 20261224/04 | 9 | 2 | 1.03 | 0.65 | 1.68 | 1.08 | +0.50 | 295 |
| 20261224/05 | 9 | 8 | 5.25 | 4.57 | 9.82 | 7.43 | -4.21 | 252 |
| 20261224/06 | 9 | 6 | 3.57 | 2.32 | 5.88 | 4.11 | -0.20 | 195 |
| 20261224/10 | 9 | 0 | 0.05 | -3.98 | -3.93 | -3.96 | +nan | 191 |
| 20261224/11 | 9 | 4 | 2.53 | 3.87 | 6.40 | 4.82 | +0.03 | 174 |
| 20261224/12 | 10 | 6 | 2.01 | -5.13 | -3.11 | -4.40 | -0.33 | 189 |
| 20261224/13 | 9 | 3 | 2.51 | 4.25 | 6.75 | 5.11 | -1.70 | 199 |
| 20261224/14 | 10 | 6 | 2.52 | -4.99 | -2.47 | -3.98 | -2.99 | 187 |
| 20261224/15 | 10 | 5 | 2.19 | 2.91 | 5.10 | 3.79 | +0.09 | 192 |
| 20261224/16 | 10 | 0 | 0.72 | -1.81 | -1.10 | -1.52 | +nan | 191 |
| 20261224/16 | 10 | 0 | 0.47 | 1.57 | 2.04 | 1.75 | +nan | 192 |
| 20261224/17 | 11 | 9 | 1.62 | -5.69 | -4.08 | -5.04 | -2.99 | 195 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Paul win by KO/TKO/DQ? | 5.26 | -29.11 | -23.85 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.55 | -26.27 | -20.72 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | -15.60 | -13.57 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -14.20 | -13.45 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 6.94 | -18.22 | -11.28 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 2.19 | -10.18 | -7.99 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.01 | -15.24 | -6.23 |
| Trump tries to fire Warsh by December 31, 2027? | 0.55 | -4.00 | -3.45 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 6.30 | 0.00 | 6.30 |
| Liu Guoliang purged by March 31, 2027? | 3.15 | 3.40 | 6.55 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.24 | 3.11 | 7.35 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 19.46 | -7.01 | 12.46 |
| Will 4 Jensen Huang affairs be reported by December 31? | 11.27 | 5.29 | 16.56 |
| O/U 7.5 Rounds | 18.13 | 3.38 | 21.51 |
| Will Trump veto the chip export bill? | 22.41 | 21.27 | 43.68 |
| Will Spider-Man die in Avengers: Doomsday? | 18.07 | 62.15 | 80.21 |