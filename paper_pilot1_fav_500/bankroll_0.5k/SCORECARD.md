# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 144 (124.3 h of data).
- **Reward:** $294.01 (pessimistic $122.20, optimistic $418.79).
- **Fill PnL** (marked to mid): $-354.57 on 670 fills, $14,110 traded.
- **Net:** $-60.56, pessimistic $-232.36. That is about $-12 per day (pessimistic $-45).
- **Hours with a positive net:** 83 of 144.

- **Open inventory now:** $132.63 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-62.12, pessimistic $-233.92. Inventory at liquidation $131.07 against $132.63 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -12.11% (pessimistic -46.47%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $43.83 (pessimistic $16.89, optimistic $64.03).
- **Fill PnL** (marked to mid): $-93.24 on 158 fills, $3,171 traded.
- **Net:** $-49.41, pessimistic $-76.35. That is about $-57 per day (pessimistic $-88).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261225/04 | 8 | 0 | 1.10 | -0.87 | 0.23 | -0.46 | +nan | 193 |
| 20261225/05 | 8 | 11 | 2.13 | -10.35 | -8.22 | -9.55 | -1.39 | 262 |
| 20261225/06 | 8 | 4 | 2.08 | 5.34 | 7.42 | 6.22 | -1.26 | 194 |
| 20261225/07 | 9 | 5 | 3.42 | 3.32 | 6.74 | 4.73 | -0.90 | 203 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will the Houthis successfully target shipping by December 31, 2026? | 7.88 | -39.43 | -31.56 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 11.87 | -34.91 | -23.04 |
| US strike on Cuba by December 31? | 7.38 | -27.14 | -19.76 |
| Will Trump veto the chip export bill? | 22.59 | -35.09 | -12.50 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.37 | -31.39 | -10.02 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.08 | -13.00 | -9.92 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 9.27 | -16.92 | -7.65 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 3.27 | 0.63 | 3.90 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.85 | -0.60 | 4.25 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.92 | -1.83 | 11.09 |
| Will Spider-Man die in Avengers: Doomsday? | 5.04 | 7.81 | 12.85 |
| O/U 7.5 Rounds | 19.22 | -3.00 | 16.22 |
| Will Jake Paul win by decision? | 6.05 | 18.37 | 24.42 |
| Will 4 Jensen Huang affairs be reported by December 31? | 19.50 | 28.84 | 48.33 |