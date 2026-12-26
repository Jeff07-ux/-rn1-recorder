# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/21.

## Since start
- **Hours replayed:** 139 (119.3 h of data).
- **Reward:** $287.99 (pessimistic $122.16, optimistic $408.97).
- **Fill PnL** (marked to mid): $-216.28 on 634 fills, $14,009 traded.
- **Net:** $71.71, pessimistic $-94.11. That is about $14 per day (pessimistic $-19).
- **Hours with a positive net:** 81 of 139.

- **Open inventory now:** $172.65 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $67.45, pessimistic $-98.37. Inventory at liquidation $168.39 against $172.65 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +14.34% (pessimistic -18.82%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $49.57 (pessimistic $19.25, optimistic $67.81).
- **Fill PnL** (marked to mid): $-39.51 on 116 fills, $2,851 traded.
- **Net:** $10.06, pessimistic $-20.27. That is about $12 per day (pessimistic $-23).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261225/07 | 8 | 7 | 4.12 | 0.04 | 4.16 | 1.72 | -1.21 | 197 |
| 20261225/08 | 7 | 0 | 2.63 | 0.03 | 2.66 | 0.95 | +nan | 198 |
| 20261225/08 | 6 | 0 | 1.12 | -0.49 | 0.63 | -0.07 | +nan | 197 |
| 20261225/09 | 7 | 6 | 2.43 | -10.09 | -7.66 | -9.23 | +0.08 | 245 |
| 20261225/10 | 9 | 14 | 4.25 | 15.73 | 19.98 | 17.72 | -2.51 | 180 |
| 20261225/11 | 9 | 3 | 2.17 | 4.89 | 7.07 | 5.70 | -3.80 | 222 |
| 20261225/12 | 8 | 11 | 1.93 | -5.04 | -3.11 | -4.32 | -4.13 | 240 |
| 20261225/13 | 7 | 0 | 1.25 | 2.37 | 3.63 | 2.79 | +nan | 242 |
| 20261225/17 | 8 | 0 | 0.83 | -4.45 | -3.63 | -4.16 | +nan | 238 |
| 20261225/18 | 9 | 0 | 2.05 | 2.18 | 4.23 | 2.95 | +nan | 240 |
| 20261225/19 | 9 | 3 | 1.95 | 0.26 | 2.22 | 1.00 | -0.89 | 235 |
| 20261225/20 | 9 | 4 | 1.09 | 2.88 | 3.97 | 3.23 | -0.62 | 133 |
| 20261225/21 | 10 | 0 | 1.31 | 0.18 | 1.49 | 0.62 | +nan | 133 |
| 20261225/22 | 10 | 11 | 1.56 | -12.34 | -10.78 | -11.84 | -1.45 | 137 |
| 20261225/22 | 9 | 0 | 0.22 | 0.00 | 0.22 | 0.08 | +nan | 137 |
| 20261225/23 | 9 | 8 | 1.98 | 5.84 | 7.82 | 6.52 | -0.04 | 150 |
| 20261226/00 | 10 | 2 | 0.73 | -0.41 | 0.32 | -0.12 | -1.56 | 155 |
| 20261226/01 | 9 | 2 | 1.49 | -2.77 | -1.29 | -2.25 | -1.75 | 167 |
| 20261226/02 | 9 | 6 | 4.65 | -6.14 | -1.49 | -4.09 | -0.62 | 246 |
| 20261226/03 | 9 | 11 | 3.11 | -11.52 | -8.41 | -10.25 | -1.27 | 230 |
| 20261226/04 | 9 | 4 | 1.12 | 0.39 | 1.51 | 0.74 | -5.01 | 198 |
| 20261226/04 | 10 | 6 | 1.84 | -17.47 | -15.63 | -16.73 | -3.83 | 210 |
| 20261226/05 | 9 | 13 | 3.93 | 3.48 | 7.41 | 5.11 | +0.27 | 173 |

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
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 10.84 | -14.74 | -3.90 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 10.78 | -6.31 | 4.47 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.04 | 0.00 | 5.04 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.39 | 3.34 | 5.73 |
| Will 4 Jensen Huang affairs be reported by December 31? | 16.42 | -4.43 | 11.99 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 11.41 | 6.18 | 17.60 |
| O/U 7.5 Rounds | 19.92 | 3.38 | 23.29 |
| Will Spider-Man die in Avengers: Doomsday? | 12.80 | 45.94 | 58.74 |