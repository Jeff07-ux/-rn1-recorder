# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 64 (55.1 h of data).
- **Reward:** $125.41 (pessimistic $54.41, optimistic $185.44).
- **Fill PnL** (marked to mid): $-86.25 on 342 fills, $8,173 traded.
- **Net:** $39.16, pessimistic $-31.84. That is about $17 per day (pessimistic $-14).
- **Hours with a positive net:** 30 of 64.

- **Open inventory now:** $196.61 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $35.48, pessimistic $-35.52. Inventory at liquidation $192.93 against $196.61 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +7.83% (pessimistic -6.37%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $56.36 (pessimistic $23.86, optimistic $84.15).
- **Fill PnL** (marked to mid): $-62.51 on 143 fills, $3,619 traded.
- **Net:** $-6.15, pessimistic $-38.65. That is about $-7 per day (pessimistic $-46).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/10 | 4 | 0 | 0.68 | -7.52 | -6.84 | -7.21 | +nan | 329 |
| 20261221/11 | 3 | 4 | 0.25 | 0.33 | 0.58 | 0.43 | -0.32 | 138 |
| 20261221/12 | 5 | 3 | 1.41 | 3.93 | 5.33 | 4.52 | -0.50 | 143 |
| 20261221/13 | 4 | 13 | 2.13 | -10.57 | -8.43 | -9.71 | -1.92 | 144 |
| 20261221/14 | 4 | 4 | 1.74 | -8.46 | -6.72 | -7.87 | -1.43 | 321 |
| 20261221/15 | 5 | 2 | 1.22 | -0.86 | 0.36 | -0.41 | +0.63 | 303 |
| 20261221/15 | 6 | 2 | 0.60 | 0.99 | 1.59 | 1.22 | -0.01 | 257 |
| 20261221/16 | 6 | 14 | 1.64 | -3.65 | -2.01 | -2.92 | -1.91 | 232 |
| 20261221/17 | 6 | 2 | 3.07 | -14.69 | -11.62 | -13.37 | -20.83 | 262 |
| 20261221/18 | 5 | 7 | 1.33 | -1.77 | -0.44 | -1.19 | -0.19 | 178 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 13.73 | -27.38 | -13.65 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 1.86 | -13.00 | -11.14 |
| Will Trump veto the chip export bill? | 6.84 | -14.36 | -7.52 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 6.32 | -12.79 | -6.47 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.65 | -9.00 | -5.35 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 0.64 | -4.84 | -4.20 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 2.17 | -4.36 | -2.18 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 18.64 | -20.42 | -1.77 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 8.58 | -6.31 | 2.27 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 2.47 | 0.00 | 2.47 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.30 | 0.23 | 2.53 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 2.71 | 0.00 | 2.71 |
| O/U 7.5 Rounds | 3.67 | 0.00 | 3.67 |
| Will Argentina's monthly inflation in December 2026 be between 1.4% and 1.6%? | 6.32 | -2.56 | 3.77 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.39 | 3.34 | 5.73 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |