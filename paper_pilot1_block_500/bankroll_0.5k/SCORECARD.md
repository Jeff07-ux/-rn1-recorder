# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 74 (63.2 h of data).
- **Reward:** $148.22 (pessimistic $64.00, optimistic $218.51).
- **Fill PnL** (marked to mid): $-71.51 on 380 fills, $8,709 traded.
- **Net:** $76.70, pessimistic $-7.51. That is about $29 per day (pessimistic $-3).
- **Hours with a positive net:** 39 of 74.

- **Open inventory now:** $231.88 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $69.67, pessimistic $-14.54. Inventory at liquidation $224.85 against $231.88 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +15.34% (pessimistic -1.50%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $58.09 (pessimistic $24.74, optimistic $87.17).
- **Fill PnL** (marked to mid): $-33.64 on 118 fills, $2,478 traded.
- **Net:** $24.45, pessimistic $-8.91. That is about $29 per day (pessimistic $-11).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/19 | 7 | 2 | 1.64 | -4.50 | -2.86 | -3.82 | -1.83 | 331 |
| 20261221/20 | 4 | 2 | 2.00 | 3.58 | 5.57 | 4.35 | +1.52 | 283 |
| 20261221/23 | 4 | 4 | 0.95 | 18.06 | 19.01 | 18.43 | -0.50 | 148 |
| 20261222/00 | 5 | 3 | 2.17 | -1.19 | 0.98 | -0.43 | -0.85 | 182 |
| 20261222/01 | 5 | 10 | 2.69 | -2.02 | 0.67 | -0.98 | -0.22 | 277 |
| 20261222/02 | 6 | 9 | 1.22 | -7.80 | -6.57 | -7.29 | -0.20 | 274 |
| 20261222/03 | 5 | 5 | 2.08 | -3.47 | -1.39 | -2.53 | -0.73 | 197 |
| 20261222/04 | 7 | 2 | 1.48 | -1.47 | 0.01 | -0.90 | -2.35 | 206 |
| 20261222/04 | 6 | 2 | 0.77 | -1.42 | -0.65 | -1.11 | -0.50 | 259 |
| 20261222/05 | 6 | 4 | 1.83 | -13.27 | -11.43 | -12.45 | -1.45 | 250 |
| 20261222/06 | 7 | 8 | 3.09 | 9.42 | 12.50 | 10.55 | +0.01 | 401 |
| 20261222/07 | 6 | 3 | 1.51 | -5.35 | -3.84 | -4.83 | +0.20 | 372 |
| 20261222/08 | 6 | 5 | 1.52 | 1.03 | 2.55 | 1.65 | -0.50 | 234 |
| 20261222/09 | 6 | 1 | 0.84 | -6.70 | -5.86 | -6.36 | -4.00 | 281 |
| 20261222/10 | 4 | 2 | 0.22 | -0.23 | -0.00 | -0.15 | -0.33 | 301 |
| 20261222/10 | 4 | 0 | 1.50 | 0.30 | 1.80 | 0.80 | +nan | 289 |
| 20261222/11 | 4 | 2 | 1.84 | -3.47 | -1.63 | -2.77 | -3.10 | 184 |
| 20261222/12 | 5 | 3 | 4.41 | -3.84 | 0.58 | -2.10 | -1.43 | 177 |
| 20261222/13 | 7 | 14 | 3.60 | -13.50 | -9.90 | -11.79 | +0.68 | 126 |
| 20261222/14 | 6 | 5 | 3.00 | 4.55 | 7.55 | 6.05 | +0.41 | 174 |
| 20261222/15 | 7 | 0 | 0.81 | 3.83 | 4.64 | 4.14 | +nan | 178 |
| 20261222/15 | 6 | 5 | 1.68 | -5.18 | -3.50 | -4.57 | -2.65 | 344 |
| 20261222/16 | 7 | 13 | 2.38 | 7.60 | 9.98 | 8.57 | -0.38 | 258 |
| 20261222/17 | 6 | 19 | 1.62 | -4.20 | -2.57 | -3.60 | -0.98 | 169 |
| 20261222/18 | 9 | 3 | 3.32 | -9.55 | -6.23 | -8.21 | -1.88 | 150 |
| 20261222/19 | 8 | 3 | 2.78 | -4.28 | -1.49 | -2.99 | -2.70 | 162 |
| 20261222/20 | 9 | 7 | 2.18 | -0.58 | 1.60 | 0.27 | +0.32 | 209 |
| 20261222/20 | 9 | 0 | 0.04 | -0.28 | -0.24 | -0.26 | +nan | 209 |
| 20261222/21 | 8 | 13 | 2.34 | -5.68 | -3.34 | -4.70 | -0.82 | 349 |
| 20261222/22 | 8 | 8 | 3.88 | -2.62 | 1.25 | -0.93 | -1.06 | 275 |
| 20261222/23 | 7 | 11 | 4.72 | -1.96 | 2.76 | 0.22 | -2.36 | 225 |
| 20261223/00 | 7 | 1 | 1.29 | 1.70 | 2.99 | 2.15 | +1.65 | 211 |
| 20261223/01 | 7 | 5 | 3.08 | -8.50 | -5.42 | -7.07 | -2.20 | 261 |
| 20261223/02 | 8 | 0 | 2.32 | 0.00 | 2.32 | 0.93 | +nan | 261 |
| 20261223/03 | 8 | 1 | 0.78 | 1.83 | 2.61 | 2.16 | +0.50 | 246 |
| 20261223/04 | 8 | 6 | 1.60 | -1.22 | 0.38 | -0.54 | -3.84 | 269 |
| 20261223/05 | 8 | 3 | 3.08 | -13.14 | -10.06 | -11.74 | -0.85 | 259 |
| 20261223/06 | 8 | 19 | 3.89 | -4.10 | -0.21 | -2.52 | -1.82 | 197 |
| 20261223/07 | 7 | 5 | 2.10 | 2.33 | 4.44 | 3.03 | +1.15 | 223 |
| 20261223/08 | 7 | 4 | 2.59 | 2.76 | 5.34 | 3.86 | +0.59 | 196 |
| 20261223/09 | 8 | 0 | 0.67 | 0.18 | 0.85 | 0.47 | +nan | 196 |
| 20261223/09 | 9 | 6 | 2.05 | -0.47 | 1.58 | 0.33 | -0.04 | 217 |
| 20261223/10 | 8 | 5 | 2.67 | -0.14 | 2.53 | 1.02 | -2.03 | 240 |
| 20261223/11 | 7 | 4 | 2.28 | -0.27 | 2.00 | 0.68 | +0.23 | 253 |
| 20261223/12 | 8 | 5 | 3.91 | 4.75 | 8.67 | 6.57 | -0.30 | 205 |
| 20261223/13 | 8 | 0 | 3.34 | 0.58 | 3.91 | 2.05 | +nan | 206 |
| 20261223/14 | 7 | 5 | 1.70 | -9.44 | -7.75 | -8.81 | -1.04 | 214 |
| 20261223/14 | 8 | 4 | 1.51 | 14.46 | 15.97 | 15.13 | -0.20 | 232 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.42 | -13.49 | -7.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.08 | -9.00 | -4.92 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 0.64 | -4.84 | -4.20 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 5.82 | -8.90 | -3.08 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 2.34 | -4.36 | -2.02 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 18.64 | -20.42 | -1.77 |
| Will Paul win by KO/TKO/DQ? | 4.26 | -1.00 | 3.26 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 6.32 | -2.56 | 3.77 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 10.78 | -6.31 | 4.47 |
| Will 4 Jensen Huang affairs be reported by December 31? | 9.22 | -3.77 | 5.44 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.39 | 3.34 | 5.73 |
| O/U 7.5 Rounds | 9.35 | -1.24 | 8.11 |
| Will Trump veto the chip export bill? | 12.02 | 8.37 | 20.39 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |