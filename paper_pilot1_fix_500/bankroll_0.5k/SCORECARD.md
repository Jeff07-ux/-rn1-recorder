# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 84 (72.3 h of data).
- **Reward:** $155.29 (pessimistic $67.16, optimistic $228.69).
- **Fill PnL** (marked to mid): $-64.51 on 414 fills, $8,003 traded.
- **Net:** $90.78, pessimistic $2.65. That is about $30 per day (pessimistic $1).
- **Hours with a positive net:** 49 of 84.

- **Open inventory now:** $190.78 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $87.97, pessimistic $-0.16. Inventory at liquidation $187.97 against $190.78 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +18.16% (pessimistic +0.53%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $49.99 (pessimistic $20.94, optimistic $72.87).
- **Fill PnL** (marked to mid): $-4.95 on 102 fills, $1,813 traded.
- **Net:** $45.04, pessimistic $15.98. That is about $52 per day (pessimistic $18).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/01 | 5 | 6 | 2.30 | 0.87 | 3.17 | 1.74 | +1.00 | 205 |
| 20261222/02 | 6 | 9 | 1.15 | -10.64 | -9.49 | -10.17 | +0.19 | 246 |
| 20261222/03 | 6 | 5 | 1.76 | 1.63 | 3.39 | 2.40 | +0.66 | 253 |
| 20261222/04 | 6 | 1 | 1.18 | 0.38 | 1.56 | 0.82 | -4.50 | 333 |
| 20261222/04 | 6 | 1 | 0.73 | -3.92 | -3.20 | -3.65 | +0.00 | 314 |
| 20261222/05 | 7 | 5 | 2.63 | 3.13 | 5.76 | 4.10 | +0.40 | 259 |
| 20261222/06 | 7 | 7 | 1.35 | 3.01 | 4.36 | 3.51 | +0.24 | 271 |
| 20261222/07 | 7 | 1 | 1.22 | -10.88 | -9.66 | -10.40 | -5.50 | 280 |
| 20261222/08 | 8 | 8 | 2.30 | -2.79 | -0.49 | -1.89 | -0.30 | 276 |
| 20261222/09 | 6 | 4 | 1.19 | 2.19 | 3.38 | 2.63 | +0.50 | 286 |
| 20261222/10 | 7 | 2 | 0.21 | -1.96 | -1.75 | -1.88 | -0.61 | 300 |
| 20261222/10 | 7 | 3 | 1.61 | -1.09 | 0.52 | -0.44 | -0.10 | 232 |
| 20261222/11 | 6 | 2 | 1.43 | -8.24 | -6.81 | -7.72 | -3.10 | 241 |
| 20261222/12 | 8 | 12 | 2.55 | 1.48 | 4.02 | 2.57 | +1.02 | 219 |
| 20261222/13 | 8 | 9 | 3.00 | -10.28 | -7.28 | -8.84 | +0.50 | 189 |
| 20261222/14 | 9 | 5 | 1.24 | 4.21 | 5.45 | 4.65 | +0.46 | 231 |
| 20261222/15 | 9 | 0 | 0.52 | 2.65 | 3.17 | 2.85 | +nan | 234 |
| 20261222/15 | 7 | 6 | 0.61 | 4.98 | 5.59 | 5.23 | -0.02 | 234 |
| 20261222/16 | 9 | 8 | 3.27 | -6.19 | -2.92 | -4.92 | -1.43 | 220 |
| 20261222/17 | 8 | 5 | 1.71 | 7.60 | 9.31 | 8.25 | +0.67 | 192 |
| 20261222/18 | 10 | 4 | 3.21 | 1.25 | 4.46 | 2.53 | +0.45 | 192 |
| 20261222/19 | 10 | 11 | 3.84 | -1.50 | 2.33 | -0.05 | -4.81 | 131 |
| 20261222/20 | 10 | 7 | 2.73 | 1.01 | 3.74 | 2.04 | +0.32 | 180 |
| 20261222/20 | 11 | 4 | 0.04 | -2.78 | -2.74 | -2.77 | -3.34 | 192 |
| 20261222/21 | 11 | 25 | 1.90 | -4.76 | -2.86 | -4.01 | -0.27 | 235 |
| 20261222/22 | 9 | 4 | 3.88 | 6.21 | 10.09 | 6.93 | +0.56 | 244 |
| 20261222/23 | 10 | 1 | 2.48 | -3.68 | -1.20 | -2.74 | +0.00 | 230 |
| 20261223/00 | 9 | 0 | 1.07 | -1.60 | -0.53 | -1.20 | +nan | 229 |
| 20261223/01 | 9 | 2 | 1.20 | 1.50 | 2.70 | 1.97 | +0.40 | 243 |
| 20261223/02 | 10 | 3 | 0.96 | 0.20 | 1.16 | 0.60 | -2.43 | 262 |
| 20261223/03 | 9 | 0 | 1.01 | -1.21 | -0.20 | -0.76 | +nan | 260 |
| 20261223/04 | 9 | 6 | 1.98 | -3.78 | -1.80 | -2.99 | -1.97 | 265 |
| 20261223/05 | 9 | 2 | 2.74 | -6.97 | -4.23 | -5.76 | +0.25 | 251 |
| 20261223/06 | 9 | 19 | 2.60 | -5.44 | -2.85 | -4.22 | -0.29 | 199 |
| 20261223/07 | 8 | 5 | 1.41 | 2.22 | 3.63 | 2.70 | +1.15 | 226 |
| 20261223/08 | 8 | 4 | 2.39 | 2.29 | 4.68 | 3.34 | +0.59 | 212 |
| 20261223/09 | 8 | 0 | 0.59 | 0.39 | 0.98 | 0.67 | +nan | 212 |
| 20261223/09 | 9 | 6 | 1.36 | -1.95 | -0.58 | -1.42 | -0.26 | 169 |
| 20261223/10 | 10 | 3 | 2.75 | 0.14 | 2.89 | 1.63 | -3.44 | 189 |
| 20261223/11 | 9 | 3 | 2.34 | 0.01 | 2.35 | 0.95 | +0.50 | 212 |
| 20261223/12 | 9 | 0 | 2.51 | 4.05 | 6.56 | 5.06 | +nan | 216 |
| 20261223/13 | 9 | 0 | 3.40 | -1.41 | 1.99 | 0.09 | +nan | 214 |
| 20261223/14 | 8 | 6 | 1.60 | -12.06 | -10.46 | -11.46 | -0.70 | 224 |
| 20261223/14 | 9 | 4 | 1.11 | 14.46 | 15.57 | 14.94 | -0.20 | 242 |
| 20261223/15 | 8 | 6 | 1.88 | 5.75 | 7.63 | 6.60 | -2.20 | 173 |
| 20261223/16 | 8 | 2 | 1.45 | 2.96 | 4.41 | 3.67 | +2.50 | 196 |
| 20261223/17 | 9 | 0 | 4.57 | -0.72 | 3.86 | 1.77 | +nan | 195 |
| 20261223/18 | 9 | 1 | 2.80 | -1.54 | 1.26 | -0.36 | +5.50 | 191 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.55 | -26.27 | -20.72 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | -15.60 | -13.57 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -14.20 | -13.45 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.34 | -15.24 | -10.89 |
| Anthropic announces its own chip before 2028? | 8.16 | -15.94 | -7.78 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 4.96 | -8.90 | -3.94 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.56 | -4.78 | -2.22 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 4.68 | 0.00 | 4.68 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 18.63 | -12.67 | 5.96 |
| Liu Guoliang purged by March 31, 2027? | 3.15 | 3.40 | 6.55 |
| Will the Starship for SpaceX Starship Flight Test 16 achieve a successful splash | 4.24 | 3.11 | 7.35 |
| O/U 7.5 Rounds | 11.46 | -2.48 | 8.98 |
| Will 4 Jensen Huang affairs be reported by December 31? | 6.96 | 3.13 | 10.09 |
| Will Trump veto the chip export bill? | 11.52 | 20.31 | 31.84 |
| Will Spider-Man die in Avengers: Doomsday? | 18.07 | 62.15 | 80.21 |