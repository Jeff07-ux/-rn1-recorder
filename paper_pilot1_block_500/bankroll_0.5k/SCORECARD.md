# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 116 (99.5 h of data).
- **Reward:** $240.23 (pessimistic $103.64, optimistic $344.09).
- **Fill PnL** (marked to mid): $-183.82 on 523 fills, $11,295 traded.
- **Net:** $56.41, pessimistic $-80.18. That is about $14 per day (pessimistic $-19).
- **Hours with a positive net:** 66 of 116.

- **Open inventory now:** $171.62 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $54.26, pessimistic $-82.33. Inventory at liquidation $169.47 against $171.62 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +11.28% (pessimistic -16.04%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 7 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $40.99 (pessimistic $16.51, optimistic $61.22).
- **Fill PnL** (marked to mid): $-123.55 on 82 fills, $1,723 traded.
- **Net:** $-82.56, pessimistic $-107.04. That is about $-98 per day (pessimistic $-127).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261225/00 | 8 | 2 | 1.45 | 9.42 | 10.87 | 9.97 | -0.85 | 199 |
| 20261225/01 | 7 | 1 | 1.13 | 1.70 | 2.83 | 2.11 | -1.40 | 138 |
| 20261225/02 | 8 | 9 | 2.89 | 1.73 | 4.62 | 3.07 | -0.12 | 222 |
| 20261225/03 | 6 | 0 | 0.71 | -1.39 | -0.68 | -1.09 | +nan | 221 |
| 20261225/03 | 7 | 1 | 1.33 | -5.48 | -4.15 | -4.97 | -4.50 | 254 |
| 20261225/04 | 8 | 5 | 1.63 | 4.67 | 6.30 | 5.28 | -2.54 | 150 |
| 20261225/05 | 7 | 9 | 2.73 | -0.07 | 2.66 | 1.03 | +0.05 | 251 |
| 20261225/06 | 7 | 5 | 1.81 | -7.05 | -5.24 | -6.33 | -1.58 | 172 |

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
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 1.88 | -5.40 | -3.52 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 19.53 | -15.24 | 4.28 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 10.78 | -6.31 | 4.47 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.04 | 0.00 | 5.04 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.39 | 3.34 | 5.73 |
| Will 4 Jensen Huang affairs be reported by December 31? | 14.64 | 1.17 | 15.81 |
| O/U 7.5 Rounds | 19.92 | 3.38 | 23.29 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |