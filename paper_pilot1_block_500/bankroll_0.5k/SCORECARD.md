# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 108 (92.4 h of data).
- **Reward:** $226.53 (pessimistic $98.10, optimistic $322.92).
- **Fill PnL** (marked to mid): $-187.34 on 491 fills, $10,732 traded.
- **Net:** $39.19, pessimistic $-89.24. That is about $10 per day (pessimistic $-23).
- **Hours with a positive net:** 61 of 108.

- **Open inventory now:** $182.74 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $38.63, pessimistic $-89.80. Inventory at liquidation $182.18 against $182.74 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +7.84% (pessimistic -17.85%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.2 h of data).
- **Reward:** $48.43 (pessimistic $20.93, optimistic $67.22).
- **Fill PnL** (marked to mid): $-136.39 on 83 fills, $1,665 traded.
- **Net:** $-87.96, pessimistic $-115.45. That is about $-105 per day (pessimistic $-137).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261223/15 | 7 | 6 | 1.80 | 5.48 | 7.28 | 6.29 | -2.20 | 162 |
| 20261223/16 | 7 | 2 | 2.16 | 2.96 | 5.12 | 4.01 | +2.50 | 185 |
| 20261223/17 | 8 | 0 | 4.60 | -0.72 | 3.88 | 1.77 | +nan | 184 |
| 20261223/18 | 8 | 1 | 3.55 | -1.54 | 2.00 | 0.00 | +5.50 | 180 |
| 20261223/19 | 8 | 4 | 2.24 | -2.37 | -0.13 | -1.40 | -3.50 | 194 |
| 20261223/19 | 8 | 0 | 0.09 | 0.00 | 0.09 | 0.04 | +nan | 194 |
| 20261223/20 | 9 | 1 | 2.80 | -0.44 | 2.36 | 0.76 | +2.50 | 191 |
| 20261223/21 | 10 | 1 | 6.01 | -3.80 | 2.21 | -1.60 | +0.50 | 185 |
| 20261223/22 | 9 | 7 | 2.89 | -1.18 | 1.72 | -0.07 | -1.04 | 201 |
| 20261223/23 | 8 | 6 | 3.75 | 22.16 | 25.92 | 23.93 | -2.33 | 222 |
| 20261224/00 | 7 | 7 | 3.96 | -5.48 | -1.52 | -3.52 | -0.75 | 159 |
| 20261224/01 | 8 | 1 | 2.02 | 4.92 | 6.94 | 5.75 | +0.50 | 196 |
| 20261224/01 | 8 | 2 | 1.55 | -5.85 | -4.30 | -5.21 | -4.00 | 242 |
| 20261224/02 | 8 | 9 | 2.10 | -17.79 | -15.69 | -16.89 | -1.53 | 235 |
| 20261224/03 | 8 | 0 | 3.30 | 3.24 | 6.54 | 4.65 | +nan | 238 |
| 20261224/04 | 8 | 2 | 1.61 | -0.14 | 1.48 | 0.56 | +0.50 | 289 |
| 20261224/05 | 8 | 8 | 5.22 | 8.00 | 13.22 | 10.85 | -4.21 | 249 |
| 20261224/06 | 8 | 4 | 1.37 | 3.78 | 5.15 | 4.45 | +0.17 | 237 |
| 20261224/10 | 8 | 0 | 0.05 | -8.95 | -8.90 | -8.93 | +nan | 228 |
| 20261224/11 | 8 | 6 | 2.13 | 1.15 | 3.28 | 1.96 | -1.17 | 217 |
| 20261224/12 | 8 | 5 | 1.58 | -1.02 | 0.56 | -0.47 | -0.65 | 136 |
| 20261224/13 | 8 | 2 | 2.36 | 3.43 | 5.79 | 4.23 | -2.00 | 152 |
| 20261224/14 | 9 | 4 | 3.48 | -4.63 | -1.15 | -3.27 | -2.33 | 103 |
| 20261224/15 | 9 | 7 | 2.65 | -26.80 | -24.15 | -25.63 | -7.81 | 169 |
| 20261224/16 | 9 | 0 | 0.75 | 4.77 | 5.53 | 5.07 | +nan | 174 |
| 20261224/16 | 10 | 0 | 0.64 | 0.34 | 0.98 | 0.59 | +nan | 174 |
| 20261224/17 | 9 | 10 | 1.72 | -61.49 | -59.77 | -60.82 | -8.46 | 156 |
| 20261224/18 | 9 | 9 | 3.11 | -2.51 | 0.60 | -1.15 | +0.78 | 149 |
| 20261224/19 | 8 | 1 | 2.36 | -5.20 | -2.84 | -4.24 | -0.95 | 150 |
| 20261224/20 | 9 | 3 | 2.20 | 0.75 | 2.95 | 1.76 | +1.00 | 102 |
| 20261224/21 | 9 | 1 | 1.41 | 0.78 | 2.20 | 1.36 | -0.00 | 154 |
| 20261224/21 | 10 | 0 | 0.46 | -0.94 | -0.48 | -0.72 | +nan | 153 |
| 20261224/22 | 11 | 1 | 0.95 | -18.24 | -17.29 | -17.87 | +0.00 | 136 |
| 20261224/23 | 10 | 1 | 1.44 | -8.51 | -7.07 | -7.97 | -6.80 | 183 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Trump veto the chip export bill? | 26.32 | -47.29 | -20.97 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.55 | -23.00 | -18.45 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Will PPI YoY be 5.2% or less in December? | 0.76 | -9.50 | -8.74 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.42 | -13.49 | -7.08 |
| Will Paul win by KO/TKO/DQ? | 6.45 | -13.51 | -7.06 |
| Trump tries to fire Warsh by December 31, 2027? | 1.30 | -4.00 | -2.70 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 6.32 | -2.56 | 3.77 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 10.78 | -6.31 | 4.47 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.04 | 0.00 | 5.04 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.39 | 3.34 | 5.73 |
| Will 4 Jensen Huang affairs be reported by December 31? | 13.70 | -0.32 | 13.38 |
| O/U 7.5 Rounds | 19.92 | -3.44 | 16.48 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |