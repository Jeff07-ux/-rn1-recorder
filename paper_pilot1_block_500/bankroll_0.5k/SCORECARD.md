# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 91 (78.4 h of data).
- **Reward:** $197.87 (pessimistic $86.46, optimistic $280.97).
- **Fill PnL** (marked to mid): $-64.05 on 437 fills, $9,486 traded.
- **Net:** $133.82, pessimistic $22.41. That is about $41 per day (pessimistic $7).
- **Hours with a positive net:** 52 of 91.

- **Open inventory now:** $249.36 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $127.29, pessimistic $15.88. Inventory at liquidation $242.83 against $249.36 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +26.76% (pessimistic +4.48%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $67.11 (pessimistic $29.96, optimistic $87.47).
- **Fill PnL** (marked to mid): $16.93 on 86 fills, $1,189 traded.
- **Net:** $84.03, pessimistic $46.89. That is about $96 per day (pessimistic $53).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Will PPI YoY be 5.2% or less in December? | 0.76 | -9.50 | -8.74 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.42 | -13.49 | -7.08 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 0.64 | -4.84 | -4.20 |
| Trump tries to fire Warsh by December 31, 2027? | 1.30 | -4.00 | -2.70 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 18.64 | -20.41 | -1.77 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 10.78 | -6.31 | 4.47 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.04 | 0.00 | 5.04 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.39 | 3.34 | 5.73 |
| Will Paul win by KO/TKO/DQ? | 6.08 | 0.34 | 6.42 |
| O/U 7.5 Rounds | 16.64 | 0.48 | 17.12 |
| Will Trump veto the chip export bill? | 24.25 | 26.96 | 51.21 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |