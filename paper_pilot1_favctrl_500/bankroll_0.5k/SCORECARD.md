# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 240 (207.1 h of data).
- **Reward:** $496.26 (pessimistic $199.09, optimistic $699.24).
- **Fill PnL** (marked to mid): $-404.42 on 1,290 fills, $25,995 traded.
- **Net:** $91.84, pessimistic $-205.33. That is about $11 per day (pessimistic $-24).
- **Hours with a positive net:** 135 of 240.

- **Open inventory now:** $273.88 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $84.77, pessimistic $-212.40. Inventory at liquidation $266.81 against $273.88 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +18.37% (pessimistic -41.07%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $35.29 (pessimistic $12.95, optimistic $52.32).
- **Fill PnL** (marked to mid): $-15.35 on 98 fills, $2,464 traded.
- **Net:** $19.94, pessimistic $-2.41. That is about $23 per day (pessimistic $-3).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/14 | 13 | 9 | 1.48 | -0.22 | 1.26 | 0.37 | -2.64 | 167 |
| 20261228/15 | 14 | 13 | 0.98 | -3.97 | -2.98 | -3.63 | -0.32 | 203 |
| 20261228/16 | 13 | 14 | 1.58 | 4.65 | 6.23 | 5.38 | +0.70 | 240 |
| 20261228/17 | 12 | 12 | 2.98 | -3.91 | -0.92 | -2.69 | -2.23 | 171 |
| 20261228/18 | 14 | 2 | 3.75 | -2.37 | 1.39 | -0.81 | +0.21 | 198 |
| 20261228/19 | 13 | 0 | 0.23 | -2.07 | -1.84 | -1.99 | +nan | 196 |
| 20261228/19 | 13 | 8 | 5.83 | -0.98 | 4.85 | 1.69 | -1.05 | 241 |
| 20261228/20 | 12 | 0 | 2.91 | -2.16 | 0.75 | -0.83 | +nan | 239 |
| 20261228/21 | 13 | 0 | 1.45 | -2.98 | -1.53 | -2.39 | +nan | 236 |
| 20261228/22 | 13 | 5 | 3.15 | -2.24 | 0.91 | -0.93 | +0.59 | 267 |
| 20261228/23 | 13 | 0 | 2.29 | 1.97 | 4.26 | 2.91 | +nan | 269 |
| 20261229/00 | 12 | 9 | 0.55 | -1.45 | -0.90 | -1.23 | +0.53 | 383 |
| 20261229/00 | 12 | 3 | 0.15 | 2.77 | 2.92 | 2.82 | -0.62 | 367 |
| 20261229/01 | 11 | 2 | 1.04 | 0.14 | 1.18 | 0.52 | +0.25 | 204 |
| 20261229/02 | 12 | 1 | 1.17 | 3.11 | 4.28 | 3.50 | +1.50 | 265 |
| 20261229/03 | 12 | 5 | 2.47 | 1.79 | 4.26 | 2.66 | -0.79 | 275 |
| 20261229/04 | 13 | 13 | 10.06 | 4.56 | 14.62 | 8.53 | -0.67 | 285 |
| 20261229/05 | 13 | 7 | 4.88 | -10.76 | -5.88 | -9.01 | +0.14 | 357 |
| 20261229/05 | 12 | 0 | 0.04 | 0.00 | 0.04 | 0.01 | +nan | 357 |
| 20261229/06 | 12 | 7 | 0.84 | -2.88 | -2.04 | -2.60 | -0.19 | 303 |
| 20261229/07 | 13 | 11 | 3.48 | 4.89 | 8.37 | 6.02 | +0.25 | 75 |
| 20261229/08 | 15 | 0 | 2.31 | -1.15 | 1.16 | -0.35 | +nan | 74 |
| 20261229/09 | 15 | 6 | 1.49 | -11.41 | -9.92 | -10.89 | +0.09 | 147 |
| 20261229/10 | 16 | 1 | 2.42 | 0.40 | 2.82 | 1.44 | +0.50 | 191 |
| 20261229/11 | 16 | 2 | 0.98 | 2.08 | 3.06 | 2.30 | -3.25 | 157 |
| 20261229/18 | 12 | 6 | 1.17 | -5.47 | -4.31 | -5.07 | +0.71 | 191 |
| 20261229/19 | 15 | 1 | 1.58 | 2.34 | 3.92 | 2.93 | +1.00 | 138 |
| 20261229/20 | 14 | 3 | 1.17 | -4.00 | -2.83 | -3.59 | -0.92 | 131 |
| 20261229/21 | 14 | 6 | 1.77 | -4.69 | -2.92 | -4.05 | -2.30 | 163 |
| 20261229/22 | 14 | 0 | 1.65 | 0.71 | 2.37 | 1.28 | +nan | 164 |
| 20261229/23 | 14 | 3 | 1.25 | -3.27 | -2.02 | -2.79 | +0.00 | 181 |
| 20261229/23 | 13 | 2 | 0.45 | 1.30 | 1.75 | 1.48 | +0.68 | 175 |
| 20261230/00 | 13 | 2 | 1.56 | -9.36 | -7.80 | -8.64 | +0.77 | 150 |
| 20261230/01 | 13 | 16 | 1.41 | 0.43 | 1.84 | 0.95 | -0.11 | 185 |
| 20261230/02 | 14 | 1 | 2.03 | 2.54 | 4.57 | 3.25 | -1.00 | 176 |
| 20261230/03 | 14 | 1 | 2.15 | -2.50 | -0.35 | -1.71 | +1.00 | 198 |
| 20261230/04 | 14 | 8 | 2.38 | 4.96 | 7.33 | 5.89 | -2.00 | 161 |
| 20261230/04 | 13 | 0 | 0.09 | 0.00 | 0.09 | 0.04 | +nan | 161 |
| 20261230/05 | 13 | 4 | 2.74 | -1.32 | 1.42 | -0.32 | -1.60 | 161 |
| 20261230/06 | 13 | 1 | 1.11 | -0.55 | 0.57 | -0.14 | +0.50 | 209 |
| 20261230/07 | 12 | 2 | 0.88 | -0.01 | 0.87 | 0.33 | +1.00 | 148 |
| 20261230/08 | 14 | 5 | 3.01 | -0.60 | 2.41 | 0.63 | -0.41 | 149 |
| 20261230/09 | 14 | 2 | 1.16 | -1.10 | 0.06 | -0.67 | +3.00 | 153 |
| 20261230/10 | 13 | 1 | 0.57 | -3.97 | -3.40 | -3.75 | -0.00 | 200 |
| 20261230/10 | 13 | 0 | 1.22 | 1.53 | 2.74 | 1.96 | +nan | 201 |
| 20261230/11 | 12 | 5 | 1.89 | 10.16 | 12.05 | 10.92 | -2.50 | 160 |
| 20261230/12 | 12 | 11 | 1.57 | -2.67 | -1.10 | -2.26 | +0.40 | 306 |
| 20261230/13 | 10 | 16 | 1.51 | -1.90 | -0.39 | -1.41 | -1.08 | 274 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 13.77 | -54.41 | -40.64 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.20 | -40.48 | -33.28 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.55 | -26.28 | -17.73 |
| Will Trump veto the chip export bill? | 11.23 | -25.36 | -14.13 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 19.83 | -0.44 | 19.40 |
| Will the average Ornn H200 rental price in January 2027 be above $5.00? | 11.06 | 8.82 | 19.88 |
| O/U 7.5 Rounds | 18.30 | 3.38 | 21.68 |
| Israel x Iran ceasefire continues through January 31, 2027? | 2.14 | 19.65 | 21.79 |
| Will 4 Jensen Huang affairs be reported by December 31? | 22.76 | 6.19 | 28.95 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 59.51 | -20.58 | 38.92 |
| US strike on Cuba by December 31? | 26.46 | 16.69 | 43.15 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 18.77 | 39.50 | 58.27 |