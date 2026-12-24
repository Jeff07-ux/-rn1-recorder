# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 82 (70.7 h of data).
- **Reward:** $175.66 (pessimistic $75.54, optimistic $252.22).
- **Fill PnL** (marked to mid): $-161.20 on 368 fills, $8,076 traded.
- **Net:** $14.46, pessimistic $-85.66. That is about $5 per day (pessimistic $-29).
- **Hours with a positive net:** 43 of 82.

- **Open inventory now:** $241.12 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $0.99, pessimistic $-99.13. Inventory at liquidation $227.65 against $241.12 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +2.89% (pessimistic -17.13%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $54.59 (pessimistic $23.60, optimistic $73.57).
- **Fill PnL** (marked to mid): $6.69 on 75 fills, $1,176 traded.
- **Net:** $61.28, pessimistic $30.29. That is about $71 per day (pessimistic $35).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261222/08 | 5 | 3 | 2.38 | -5.38 | -3.00 | -4.43 | -0.41 | 263 |
| 20261222/09 | 4 | 3 | 1.00 | 15.40 | 16.39 | 15.76 | -1.84 | 192 |
| 20261222/10 | 5 | 3 | 0.48 | -5.15 | -4.67 | -4.96 | -0.12 | 316 |
| 20261222/10 | 4 | 0 | 1.28 | -3.19 | -1.91 | -2.78 | +nan | 301 |
| 20261222/11 | 4 | 2 | 1.97 | 4.61 | 6.57 | 5.41 | -3.04 | 122 |
| 20261222/12 | 4 | 4 | 3.33 | -33.28 | -29.95 | -32.07 | -1.42 | 369 |
| 20261222/13 | 4 | 10 | 2.06 | -21.77 | -19.71 | -20.73 | +1.86 | 144 |
| 20261222/14 | 6 | 8 | 3.15 | -3.60 | -0.45 | -1.99 | +0.44 | 228 |
| 20261222/15 | 7 | 0 | 1.01 | 8.97 | 9.98 | 9.36 | +nan | 237 |
| 20261222/15 | 6 | 4 | 1.15 | -12.18 | -11.03 | -11.69 | -5.72 | 362 |
| 20261222/16 | 6 | 9 | 2.18 | 10.45 | 12.63 | 11.49 | -1.58 | 218 |
| 20261222/17 | 7 | 14 | 3.16 | 2.36 | 5.52 | 3.69 | +0.07 | 162 |
| 20261222/18 | 8 | 1 | 3.81 | -3.77 | 0.05 | -2.21 | +1.00 | 131 |
| 20261222/19 | 8 | 3 | 3.30 | -4.58 | -1.28 | -3.25 | -1.88 | 156 |
| 20261222/20 | 9 | 2 | 1.55 | -1.86 | -0.31 | -1.27 | -0.03 | 196 |
| 20261222/20 | 9 | 2 | 0.03 | -2.40 | -2.38 | -2.39 | -3.00 | 199 |
| 20261222/21 | 10 | 21 | 2.53 | -7.57 | -5.04 | -6.36 | +0.21 | 349 |
| 20261222/22 | 10 | 13 | 3.55 | -4.31 | -0.75 | -2.51 | +0.67 | 142 |
| 20261222/23 | 11 | 5 | 5.34 | 1.57 | 6.91 | 4.71 | -2.00 | 130 |
| 20261223/00 | 10 | 1 | 2.16 | 2.20 | 4.36 | 3.19 | +1.65 | 117 |
| 20261223/01 | 9 | 2 | 3.00 | -5.50 | -2.50 | -4.08 | -4.00 | 166 |
| 20261223/02 | 9 | 2 | 2.77 | -4.20 | -1.43 | -3.03 | -3.15 | 164 |
| 20261223/03 | 9 | 0 | 1.36 | 1.95 | 3.31 | 2.50 | +nan | 165 |
| 20261223/04 | 9 | 4 | 2.13 | -1.53 | 0.60 | -0.67 | -3.72 | 196 |
| 20261223/05 | 8 | 0 | 2.24 | -16.19 | -13.95 | -15.39 | +nan | 179 |
| 20261223/06 | 9 | 15 | 2.55 | 2.50 | 5.04 | 3.42 | -2.19 | 205 |
| 20261223/07 | 7 | 0 | 1.88 | 2.17 | 4.06 | 2.85 | +nan | 207 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 6.04 | -16.92 | -10.88 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.37 | -31.39 | -10.02 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.08 | -13.00 | -9.92 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.37 | -6.00 | -5.63 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 7.23 | -12.40 | -5.17 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 4.04 | -8.06 | -4.02 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.85 | -0.60 | 4.25 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will Jake Paul win by decision? | 5.59 | 0.89 | 6.48 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.92 | -1.83 | 11.09 |
| Will Spider-Man die in Avengers: Doomsday? | 5.04 | 7.81 | 12.85 |
| O/U 7.5 Rounds | 16.66 | 0.66 | 17.32 |
| Will 4 Jensen Huang affairs be reported by December 31? | 11.15 | 18.87 | 30.02 |
| Will Trump veto the chip export bill? | 18.62 | 18.01 | 36.62 |