# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 109 (93.4 h of data).
- **Reward:** $223.79 (pessimistic $95.17, optimistic $317.53).
- **Fill PnL** (marked to mid): $-238.02 on 480 fills, $10,056 traded.
- **Net:** $-14.22, pessimistic $-142.85. That is about $-4 per day (pessimistic $-37).
- **Hours with a positive net:** 61 of 109.

- **Open inventory now:** $193.38 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-31.94, pessimistic $-160.57. Inventory at liquidation $175.66 against $193.38 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -2.84% (pessimistic -28.57%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $42.78 (pessimistic $17.25, optimistic $58.21).
- **Fill PnL** (marked to mid): $-71.13 on 104 fills, $1,881 traded.
- **Net:** $-28.36, pessimistic $-53.88. That is about $-34 per day (pessimistic $-64).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/08 | 7 | 4 | 2.62 | 2.49 | 5.11 | 3.65 | +0.59 | 258 |
| 20261223/09 | 7 | 2 | 0.55 | 1.35 | 1.90 | 1.58 | +0.50 | 242 |
| 20261223/09 | 8 | 2 | 1.52 | -0.01 | 1.51 | 0.58 | -0.44 | 232 |
| 20261223/10 | 8 | 5 | 1.79 | -2.95 | -1.15 | -2.16 | -2.91 | 232 |
| 20261223/11 | 7 | 0 | 2.15 | 1.18 | 3.34 | 2.15 | +nan | 233 |
| 20261223/12 | 8 | 0 | 2.32 | 1.25 | 3.57 | 2.12 | +nan | 234 |
| 20261223/13 | 8 | 3 | 3.24 | 3.68 | 6.92 | 5.08 | -39.95 | 223 |
| 20261223/14 | 7 | 8 | 1.68 | -15.22 | -13.54 | -14.60 | -0.80 | 266 |
| 20261223/14 | 8 | 6 | 1.36 | 15.20 | 16.57 | 15.81 | -1.14 | 238 |
| 20261223/15 | 7 | 6 | 1.87 | -6.76 | -4.89 | -6.00 | -2.90 | 177 |
| 20261223/16 | 7 | 2 | 1.99 | 3.51 | 5.50 | 4.46 | +2.50 | 200 |
| 20261223/17 | 8 | 0 | 3.54 | -0.81 | 2.73 | 1.24 | +nan | 199 |
| 20261223/18 | 8 | 1 | 2.31 | -1.46 | 0.85 | -0.48 | +5.50 | 195 |
| 20261223/19 | 8 | 5 | 1.63 | 0.93 | 2.55 | 1.68 | -3.00 | 204 |
| 20261223/19 | 7 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 204 |
| 20261223/20 | 9 | 2 | 1.60 | 3.18 | 4.78 | 3.79 | +3.44 | 236 |
| 20261223/21 | 9 | 1 | 6.28 | -8.19 | -1.92 | -5.88 | +0.50 | 225 |
| 20261223/22 | 9 | 3 | 1.93 | 1.70 | 3.63 | 2.41 | -0.57 | 229 |
| 20261223/23 | 8 | 5 | 3.76 | 20.85 | 24.61 | 22.75 | -1.56 | 211 |
| 20261224/00 | 7 | 4 | 4.60 | -2.78 | 1.82 | -0.39 | -1.90 | 208 |
| 20261224/01 | 8 | 1 | 1.13 | 1.07 | 2.20 | 1.60 | +0.50 | 241 |
| 20261224/01 | 7 | 0 | 1.02 | 0.33 | 1.34 | 0.74 | +nan | 241 |
| 20261224/02 | 7 | 7 | 2.15 | -7.36 | -5.21 | -6.48 | -0.94 | 244 |
| 20261224/03 | 8 | 1 | 2.19 | 1.35 | 3.54 | 2.43 | +0.50 | 269 |
| 20261224/04 | 8 | 7 | 4.37 | -0.59 | 3.78 | 1.80 | +0.73 | 150 |
| 20261224/05 | 9 | 6 | 0.76 | 3.77 | 4.53 | 4.06 | -2.06 | 190 |
| 20261224/06 | 9 | 2 | 1.66 | 1.79 | 3.46 | 2.46 | +0.72 | 176 |
| 20261224/10 | 8 | 0 | 0.06 | 3.68 | 3.74 | 3.70 | +nan | 179 |
| 20261224/11 | 8 | 4 | 1.76 | -2.08 | -0.31 | -1.43 | -1.27 | 237 |
| 20261224/12 | 8 | 6 | 1.38 | 2.49 | 3.87 | 2.97 | -0.33 | 226 |
| 20261224/13 | 8 | 2 | 1.80 | 4.54 | 6.35 | 5.13 | -2.00 | 244 |
| 20261224/14 | 8 | 3 | 3.18 | 1.16 | 4.33 | 2.45 | -0.33 | 205 |
| 20261224/15 | 9 | 9 | 3.18 | -26.24 | -23.06 | -24.97 | -10.12 | 277 |
| 20261224/16 | 10 | 2 | 2.26 | 3.87 | 6.13 | 4.69 | +0.19 | 272 |
| 20261224/16 | 10 | 0 | 1.40 | -0.15 | 1.25 | 0.37 | +nan | 272 |
| 20261224/17 | 10 | 15 | 1.33 | -45.08 | -43.75 | -44.55 | -5.38 | 145 |
| 20261224/18 | 10 | 8 | 2.28 | 2.34 | 4.62 | 3.25 | +0.68 | 92 |
| 20261224/19 | 8 | 1 | 2.41 | -5.06 | -2.65 | -4.01 | -6.00 | 138 |
| 20261224/20 | 9 | 6 | 1.72 | 3.00 | 4.72 | 3.72 | +0.57 | 100 |
| 20261224/21 | 11 | 4 | 0.95 | 2.20 | 3.15 | 2.61 | -0.17 | 142 |
| 20261224/21 | 10 | 0 | 0.38 | 0.47 | 0.85 | 0.67 | +nan | 142 |
| 20261224/22 | 11 | 9 | 2.29 | -17.70 | -15.41 | -16.65 | -6.40 | 239 |
| 20261224/23 | 9 | 7 | 1.87 | 6.40 | 8.27 | 7.14 | -2.74 | 229 |
| 20261225/00 | 8 | 0 | 1.21 | -2.54 | -1.33 | -2.09 | +nan | 227 |
| 20261225/01 | 7 | 4 | 1.34 | -8.08 | -6.73 | -7.59 | -1.95 | 201 |
| 20261225/02 | 8 | 9 | 2.05 | -9.02 | -6.97 | -8.31 | -2.24 | 223 |
| 20261225/03 | 7 | 0 | 0.89 | 0.15 | 1.04 | 0.55 | +nan | 184 |
| 20261225/03 | 9 | 0 | 2.24 | 9.53 | 11.77 | 10.16 | +nan | 193 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will the Houthis successfully target shipping by December 31, 2026? | 7.46 | -40.82 | -33.37 |
| Will Trump veto the chip export bill? | 22.59 | -35.09 | -12.50 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.37 | -31.39 | -10.02 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.08 | -13.00 | -9.92 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.27 | -16.92 | -7.65 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.37 | -6.00 | -5.63 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.85 | -0.60 | 4.25 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 3.80 | 1.67 | 5.47 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.92 | -1.83 | 11.09 |
| Will Spider-Man die in Avengers: Doomsday? | 5.04 | 7.81 | 12.85 |
| O/U 7.5 Rounds | 19.22 | -3.00 | 16.22 |
| Will Jake Paul win by decision? | 6.05 | 18.37 | 24.42 |
| Will 4 Jensen Huang affairs be reported by December 31? | 15.27 | 25.67 | 40.94 |