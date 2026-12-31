# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/13.

## Since start
- **Hours replayed:** 247 (213.3 h of data).
- **Reward:** $543.98 (pessimistic $216.56, optimistic $770.85).
- **Fill PnL** (marked to mid): $-474.03 on 1,254 fills, $26,717 traded.
- **Net:** $69.95, pessimistic $-257.47. That is about $8 per day (pessimistic $-29).
- **Hours with a positive net:** 146 of 247.

- **Open inventory now:** $177.61 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $66.38, pessimistic $-261.04. Inventory at liquidation $174.04 against $177.61 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +13.99% (pessimistic -51.49%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,500 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $60.28 (pessimistic $22.97, optimistic $84.33).
- **Fill PnL** (marked to mid): $-91.75 on 202 fills, $5,117 traded.
- **Net:** $-31.48, pessimistic $-68.78. That is about $-36 per day (pessimistic $-78).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/09 | 12 | 3 | 1.24 | -2.06 | -0.82 | -1.63 | +0.89 | 153 |
| 20261229/10 | 12 | 1 | 1.69 | -2.56 | -0.87 | -1.89 | +0.50 | 195 |
| 20261229/11 | 12 | 1 | 0.99 | 0.79 | 1.78 | 1.01 | -1.00 | 209 |
| 20261229/18 | 11 | 10 | 1.31 | -3.48 | -2.18 | -2.97 | +0.18 | 163 |
| 20261229/19 | 14 | 1 | 1.81 | 2.29 | 4.10 | 2.95 | +1.00 | 153 |
| 20261229/20 | 13 | 4 | 1.10 | 2.89 | 3.98 | 3.36 | -0.80 | 133 |
| 20261229/21 | 13 | 1 | 1.28 | -1.35 | -0.07 | -0.88 | +0.50 | 116 |
| 20261229/22 | 13 | 0 | 2.19 | 0.86 | 3.05 | 1.75 | +nan | 117 |
| 20261229/23 | 13 | 3 | 1.61 | -1.24 | 0.37 | -0.57 | +0.00 | 164 |
| 20261229/23 | 12 | 2 | 0.67 | 1.78 | 2.45 | 2.03 | +0.71 | 151 |
| 20261230/00 | 12 | 2 | 1.56 | -0.71 | 0.85 | 0.01 | +0.79 | 149 |
| 20261230/01 | 12 | 11 | 1.85 | -4.60 | -2.76 | -3.88 | -0.53 | 203 |
| 20261230/02 | 12 | 2 | 2.40 | 1.82 | 4.22 | 2.57 | -0.62 | 186 |
| 20261230/03 | 13 | 3 | 3.01 | -1.59 | 1.42 | -0.48 | +0.11 | 189 |
| 20261230/04 | 13 | 8 | 3.07 | 9.15 | 12.21 | 10.36 | -2.00 | 161 |
| 20261230/04 | 12 | 0 | 0.12 | 0.00 | 0.12 | 0.05 | +nan | 161 |
| 20261230/05 | 12 | 5 | 2.55 | -2.44 | 0.10 | -1.50 | -1.60 | 160 |
| 20261230/06 | 12 | 1 | 1.29 | 0.03 | 1.32 | 0.54 | +0.50 | 208 |
| 20261230/07 | 11 | 2 | 1.08 | 2.19 | 3.27 | 2.60 | +1.00 | 185 |
| 20261230/08 | 13 | 9 | 2.71 | -3.98 | -1.27 | -2.85 | -0.38 | 172 |
| 20261230/09 | 13 | 0 | 1.48 | -3.02 | -1.53 | -2.53 | +nan | 169 |
| 20261230/10 | 12 | 1 | 0.84 | -3.11 | -2.28 | -2.84 | -0.00 | 217 |
| 20261230/10 | 11 | 0 | 1.17 | 2.63 | 3.80 | 3.03 | +nan | 220 |
| 20261230/11 | 11 | 4 | 2.03 | -0.23 | 1.79 | 0.53 | -4.25 | 142 |
| 20261230/12 | 10 | 7 | 1.26 | -1.93 | -0.68 | -1.64 | +0.43 | 193 |
| 20261230/13 | 9 | 5 | 1.28 | -4.30 | -3.02 | -3.86 | -2.70 | 255 |
| 20261230/14 | 10 | 3 | 1.59 | 3.60 | 5.19 | 4.17 | +0.28 | 235 |
| 20261230/15 | 11 | 6 | 1.44 | 0.46 | 1.91 | 0.99 | -0.04 | 260 |
| 20261230/15 | 12 | 1 | 0.13 | -8.17 | -8.04 | -8.12 | -0.50 | 294 |
| 20261230/16 | 12 | 15 | 2.10 | -1.84 | 0.26 | -0.95 | +0.13 | 297 |
| 20261230/17 | 13 | 11 | 2.47 | -1.95 | 0.52 | -0.90 | -0.39 | 301 |
| 20261230/18 | 11 | 8 | 3.61 | -0.04 | 3.56 | 0.97 | -0.70 | 271 |
| 20261230/19 | 12 | 4 | 2.18 | 2.11 | 4.29 | 3.10 | -0.60 | 270 |
| 20261230/20 | 11 | 10 | 1.61 | -14.29 | -12.68 | -13.59 | -2.35 | 303 |
| 20261230/21 | 11 | 5 | 0.66 | 1.53 | 2.19 | 1.82 | +0.05 | 337 |
| 20261231/00 | 9 | 0 | 0.65 | 2.95 | 3.60 | 3.18 | +nan | 340 |
| 20261231/01 | 9 | 4 | 0.64 | -7.13 | -6.49 | -6.91 | -2.34 | 156 |
| 20261231/02 | 11 | 11 | 1.70 | 1.75 | 3.44 | 2.37 | -0.21 | 210 |
| 20261231/03 | 11 | 6 | 1.72 | -1.90 | -0.18 | -1.25 | -0.03 | 233 |
| 20261231/04 | 11 | 27 | 4.40 | 3.26 | 7.67 | 4.73 | +0.20 | 225 |
| 20261231/05 | 11 | 18 | 6.74 | -35.27 | -28.53 | -32.58 | -1.44 | 228 |
| 20261231/05 | 11 | 5 | 4.48 | 5.21 | 9.69 | 6.93 | +1.17 | 200 |
| 20261231/06 | 11 | 13 | 5.50 | 6.43 | 11.93 | 8.94 | -0.69 | 200 |
| 20261231/07 | 12 | 11 | 3.84 | -16.92 | -13.08 | -15.34 | -0.65 | 165 |
| 20261231/08 | 12 | 6 | 2.47 | 7.83 | 10.31 | 8.72 | +0.36 | 158 |
| 20261231/09 | 12 | 9 | 3.65 | -4.64 | -0.99 | -3.37 | -1.25 | 210 |
| 20261231/10 | 12 | 13 | 3.86 | -18.16 | -14.31 | -16.69 | -0.94 | 182 |
| 20261231/11 | 15 | 4 | 2.29 | -10.35 | -8.05 | -9.49 | -1.02 | 178 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.95 | -55.54 | -39.58 |
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 7.70 | -40.48 | -32.78 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 5.61 | -34.16 | -28.54 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 4.88 | -29.87 | -24.99 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.13 | -28.40 | -24.27 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.15 | -26.00 | -21.85 |
| Will Paul win by KO/TKO/DQ? | 5.82 | -25.78 | -19.96 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 8.27 | -26.28 | -18.01 |
| Israel x Iran ceasefire continues through January 31, 2027? | 4.46 | 12.62 | 17.08 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 15.13 | 6.40 | 21.53 |
| O/U 7.5 Rounds | 18.28 | 3.38 | 21.66 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 15.11 | 9.16 | 24.26 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 14.48 | 12.66 | 27.14 |
| US strike on Cuba by December 31? | 23.11 | 12.06 | 35.16 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 60.84 | -18.61 | 42.23 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 17.17 | 32.42 | 49.59 |