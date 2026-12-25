# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 127 (108.7 h of data).
- **Reward:** $234.43 (pessimistic $99.77, optimistic $338.08).
- **Fill PnL** (marked to mid): $-129.01 on 590 fills, $11,130 traded.
- **Net:** $105.42, pessimistic $-29.24. That is about $23 per day (pessimistic $-6).
- **Hours with a positive net:** 74 of 127.

- **Open inventory now:** $181.21 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $100.76, pessimistic $-33.90. Inventory at liquidation $176.55 against $181.21 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +21.08% (pessimistic -5.85%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $39.60 (pessimistic $15.64, optimistic $58.88).
- **Fill PnL** (marked to mid): $-64.34 on 108 fills, $2,020 traded.
- **Net:** $-24.75, pessimistic $-48.71. That is about $-29 per day (pessimistic $-58).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/14 | 9 | 4 | 1.11 | 14.46 | 15.57 | 14.94 | -0.20 | 242 |
| 20261223/15 | 8 | 6 | 1.88 | 5.75 | 7.63 | 6.60 | -2.20 | 173 |
| 20261223/16 | 8 | 2 | 1.45 | 2.96 | 4.41 | 3.67 | +2.50 | 196 |
| 20261223/17 | 9 | 0 | 4.57 | -0.72 | 3.86 | 1.77 | +nan | 195 |
| 20261223/18 | 9 | 1 | 2.80 | -1.54 | 1.26 | -0.36 | +5.50 | 191 |
| 20261223/19 | 9 | 4 | 1.48 | -2.37 | -0.89 | -1.67 | -3.50 | 205 |
| 20261223/19 | 8 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 205 |
| 20261223/20 | 10 | 1 | 1.19 | -0.44 | 0.75 | -0.00 | +2.50 | 202 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Paul win by KO/TKO/DQ? | 5.26 | -29.11 | -23.85 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.55 | -26.27 | -20.72 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | -15.60 | -13.57 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -14.20 | -13.45 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 5.41 | -16.22 | -10.81 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 2.19 | -10.18 | -7.99 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.01 | -15.24 | -6.23 |
| Anthropic announces its own chip before 2028? | 11.08 | -15.94 | -4.85 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 6.30 | 0.00 | 6.30 |
| Liu Guoliang purged by March 31, 2027? | 3.15 | 3.40 | 6.55 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.24 | 3.11 | 7.35 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 7.51 | 1.55 | 9.06 |
| Will 4 Jensen Huang affairs be reported by December 31? | 10.79 | 5.29 | 16.08 |
| O/U 7.5 Rounds | 18.13 | 3.38 | 21.51 |
| Will Trump veto the chip export bill? | 22.41 | 21.27 | 43.68 |
| Will Spider-Man die in Avengers: Doomsday? | 18.07 | 62.15 | 80.21 |