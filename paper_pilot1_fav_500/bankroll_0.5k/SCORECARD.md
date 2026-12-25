# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 127 (109.2 h of data).
- **Reward:** $262.21 (pessimistic $109.61, optimistic $370.31).
- **Fill PnL** (marked to mid): $-308.74 on 521 fills, $11,071 traded.
- **Net:** $-46.53, pessimistic $-199.13. That is about $-10 per day (pessimistic $-44).
- **Hours with a positive net:** 71 of 127.

- **Open inventory now:** $129.75 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-54.37, pessimistic $-206.97. Inventory at liquidation $121.91 against $129.75 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -9.31% (pessimistic -39.83%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $48.02 (pessimistic $17.86, optimistic $65.99).
- **Fill PnL** (marked to mid): $-74.27 on 61 fills, $1,249 traded.
- **Net:** $-26.26, pessimistic $-56.42. That is about $-30 per day (pessimistic $-65).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/23 | 8 | 5 | 3.76 | 20.85 | 24.61 | 22.75 | -1.56 | 211 |
| 20261224/00 | 7 | 4 | 4.60 | -2.78 | 1.82 | -0.39 | -1.90 | 208 |
| 20261224/01 | 8 | 1 | 1.13 | 1.07 | 2.20 | 1.60 | +0.50 | 241 |
| 20261224/01 | 7 | 0 | 1.02 | 0.33 | 1.34 | 0.74 | +nan | 241 |
| 20261224/02 | 7 | 7 | 2.15 | -7.36 | -5.21 | -6.48 | -0.94 | 244 |
| 20261224/03 | 8 | 1 | 2.19 | 1.35 | 3.54 | 2.43 | +0.50 | 269 |
| 20261224/04 | 8 | 7 | 4.37 | -0.59 | 3.78 | 1.80 | +0.73 | 150 |
| 20261224/05 | 9 | 6 | 0.76 | 3.77 | 4.53 | 4.06 | -2.06 | 190 |
| 20261224/06 | 9 | 2 | 1.66 | 1.79 | 3.46 | 2.46 | +0.72 | 176 |
| 20261224/10 | 8 | 0 | 0.06 | 3.68 | 3.74 | 3.70 | +nan | 179 |
| 20261224/11 | 8 | 4 | 1.76 | -2.08 | -0.31 | -1.43 | -1.27 | 237 |
| 20261224/12 | 8 | 6 | 1.38 | 2.49 | 3.87 | 2.97 | -0.33 | 226 |
| 20261224/13 | 8 | 2 | 1.80 | 4.54 | 6.35 | 5.13 | -2.00 | 244 |
| 20261224/14 | 8 | 3 | 3.18 | 1.16 | 4.33 | 2.45 | -0.33 | 205 |
| 20261224/15 | 9 | 9 | 3.18 | -26.24 | -23.06 | -24.97 | -10.12 | 277 |
| 20261224/16 | 10 | 2 | 2.26 | 3.87 | 6.13 | 4.69 | +0.19 | 272 |
| 20261224/16 | 10 | 0 | 1.40 | -0.15 | 1.25 | 0.37 | +nan | 272 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will the Houthis successfully target shipping by December 31, 2026? | 7.88 | -39.43 | -31.56 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 11.87 | -32.82 | -20.94 |
| Will Trump veto the chip export bill? | 22.59 | -35.09 | -12.50 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.78 | -14.90 | -11.12 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.37 | -31.39 | -10.02 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.08 | -13.00 | -9.92 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.85 | -0.60 | 4.25 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 22.78 | -17.62 | 5.17 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.92 | -1.83 | 11.09 |
| Will Spider-Man die in Avengers: Doomsday? | 5.04 | 7.81 | 12.85 |
| O/U 7.5 Rounds | 19.22 | -3.00 | 16.22 |
| Will Jake Paul win by decision? | 6.05 | 18.37 | 24.42 |
| Will 4 Jensen Huang affairs be reported by December 31? | 17.33 | 28.48 | 45.81 |