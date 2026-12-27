# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 161 (139.0 h of data).
- **Reward:** $312.54 (pessimistic $130.05, optimistic $446.33).
- **Fill PnL** (marked to mid): $-358.32 on 754 fills, $15,638 traded.
- **Net:** $-45.78, pessimistic $-228.27. That is about $-8 per day (pessimistic $-39).
- **Hours with a positive net:** 95 of 161.

- **Open inventory now:** $202.69 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-49.04, pessimistic $-231.53. Inventory at liquidation $199.43 against $202.69 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -9.16% (pessimistic -45.65%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.7 h of data).
- **Reward:** $26.93 (pessimistic $11.07, optimistic $40.88).
- **Fill PnL** (marked to mid): $-52.19 on 113 fills, $2,244 traded.
- **Net:** $-25.26, pessimistic $-41.12. That is about $-29 per day (pessimistic $-48).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261225/08 | 8 | 3 | 2.25 | -15.98 | -13.74 | -15.22 | -0.27 | 194 |
| 20261225/08 | 7 | 0 | 1.08 | -0.54 | 0.53 | -0.17 | +nan | 194 |
| 20261225/09 | 7 | 2 | 2.31 | -15.05 | -12.74 | -14.23 | -4.10 | 151 |
| 20261225/10 | 10 | 2 | 1.99 | 7.84 | 9.84 | 8.63 | -4.00 | 125 |
| 20261225/11 | 9 | 1 | 2.37 | 0.74 | 3.11 | 1.60 | -2.00 | 117 |
| 20261225/12 | 7 | 4 | 4.74 | 0.80 | 5.54 | 2.71 | -0.29 | 233 |
| 20261225/13 | 7 | 0 | 2.92 | 1.44 | 4.36 | 2.56 | +nan | 235 |
| 20261225/17 | 8 | 0 | 1.71 | -16.94 | -15.23 | -16.25 | +nan | 218 |
| 20261225/18 | 9 | 0 | 2.13 | 5.31 | 7.44 | 6.04 | +nan | 220 |
| 20261225/19 | 9 | 1 | 2.69 | -5.95 | -3.26 | -4.95 | -0.00 | 214 |
| 20261225/20 | 9 | 4 | 2.50 | -1.61 | 0.89 | -0.75 | -0.62 | 158 |
| 20261225/21 | 10 | 0 | 1.33 | -21.31 | -19.99 | -20.90 | +nan | 137 |
| 20261225/22 | 10 | 4 | 1.54 | -4.92 | -3.39 | -4.38 | -3.74 | 132 |
| 20261225/22 | 9 | 0 | 0.13 | -1.99 | -1.85 | -1.93 | +nan | 130 |
| 20261225/23 | 9 | 2 | 0.97 | 1.85 | 2.83 | 2.21 | +0.10 | 144 |
| 20261226/00 | 10 | 5 | 1.58 | -7.41 | -5.83 | -6.96 | -2.85 | 207 |
| 20261226/01 | 9 | 44 | 4.02 | 6.01 | 10.03 | 7.67 | +0.24 | 121 |
| 20261226/02 | 10 | 23 | 3.32 | 0.27 | 3.59 | 1.69 | +0.33 | 173 |
| 20261226/03 | 10 | 6 | 2.26 | 2.78 | 5.05 | 3.73 | +0.20 | 149 |
| 20261226/04 | 11 | 0 | 0.56 | 1.08 | 1.64 | 1.29 | +nan | 150 |
| 20261226/04 | 12 | 1 | 1.94 | -11.82 | -9.88 | -11.06 | -3.00 | 161 |
| 20261226/05 | 12 | 12 | 3.03 | 2.49 | 5.52 | 3.73 | -0.20 | 114 |
| 20261226/06 | 12 | 6 | 2.58 | 7.40 | 9.98 | 8.46 | +0.53 | 200 |
| 20261226/07 | 11 | 21 | 3.12 | -0.04 | 3.09 | 1.19 | -0.04 | 169 |
| 20261226/08 | 12 | 4 | 2.09 | -7.93 | -5.84 | -7.09 | -3.27 | 237 |
| 20261226/09 | 9 | 8 | 1.45 | -0.92 | 0.53 | -0.41 | -0.35 | 174 |
| 20261226/09 | 10 | 1 | 0.38 | 0.75 | 1.12 | 0.90 | +1.50 | 171 |
| 20261226/10 | 9 | 0 | 0.84 | -1.58 | -0.74 | -1.26 | +nan | 95 |
| 20261226/11 | 12 | 2 | 1.05 | 0.15 | 1.20 | 0.55 | +1.11 | 154 |
| 20261226/12 | 11 | 1 | 1.08 | -43.28 | -42.20 | -42.87 | -16.50 | 274 |
| 20261226/13 | 10 | 13 | 1.50 | 4.38 | 5.88 | 4.97 | -5.42 | 133 |
| 20261226/14 | 11 | 9 | 3.29 | 6.84 | 10.13 | 8.39 | +0.85 | 78 |
| 20261226/15 | 12 | 0 | 0.13 | 0.00 | 0.13 | 0.05 | +nan | 78 |
| 20261226/15 | 12 | 8 | 1.18 | 2.09 | 3.27 | 2.60 | -1.31 | 104 |
| 20261226/16 | 12 | 8 | 1.91 | -0.17 | 1.74 | 0.83 | -2.67 | 103 |
| 20261226/17 | 12 | 4 | 3.08 | 0.53 | 3.61 | 1.79 | -0.27 | 240 |
| 20261226/18 | 10 | 17 | 0.61 | -3.50 | -2.88 | -3.29 | -1.31 | 166 |
| 20261226/19 | 11 | 13 | 1.89 | 9.64 | 11.52 | 10.53 | +1.19 | 153 |
| 20261226/20 | 11 | 1 | 0.75 | 1.17 | 1.91 | 1.46 | +0.00 | 123 |
| 20261226/23 | 12 | 1 | 0.57 | -1.84 | -1.27 | -1.63 | -0.00 | 197 |
| 20261227/00 | 13 | 1 | 0.46 | -0.42 | 0.04 | -0.28 | +1.50 | 146 |
| 20261227/01 | 13 | 0 | 0.55 | 0.45 | 1.00 | 0.63 | +nan | 147 |
| 20261227/02 | 12 | 5 | 0.97 | 2.13 | 3.10 | 2.50 | +0.50 | 218 |
| 20261227/03 | 13 | 4 | 0.79 | -4.05 | -3.26 | -3.75 | -0.59 | 240 |
| 20261227/04 | 13 | 2 | 0.23 | -3.11 | -2.88 | -3.02 | +0.50 | 234 |
| 20261227/04 | 13 | 0 | 0.61 | -0.51 | 0.10 | -0.28 | +nan | 234 |
| 20261227/05 | 13 | 6 | 0.78 | -14.54 | -13.76 | -14.27 | -0.57 | 215 |
| 20261227/06 | 14 | 5 | 0.72 | 1.54 | 2.26 | 1.83 | -0.48 | 203 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will the Houthis successfully target shipping by December 31, 2026? | 7.88 | -39.43 | -31.56 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 11.87 | -34.91 | -23.04 |
| US strike on Cuba by December 31? | 7.38 | -27.14 | -19.75 |
| Will Trump veto the chip export bill? | 22.59 | -35.09 | -12.50 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.37 | -31.39 | -10.02 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.08 | -13.00 | -9.92 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.27 | -16.92 | -7.65 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.85 | -0.60 | 4.25 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.92 | -1.83 | 11.09 |
| Will Spider-Man die in Avengers: Doomsday? | 5.04 | 7.81 | 12.85 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 8.42 | 6.45 | 14.87 |
| O/U 7.5 Rounds | 19.22 | -3.00 | 16.22 |
| Will Jake Paul win by decision? | 6.05 | 18.37 | 24.42 |
| Will 4 Jensen Huang affairs be reported by December 31? | 20.33 | 27.69 | 48.02 |