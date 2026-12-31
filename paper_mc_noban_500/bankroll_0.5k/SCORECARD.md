# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 189 (163.3 h of data).
- **Reward:** $586.58 (pessimistic $241.91, optimistic $805.14).
- **Fill PnL** (marked to mid): $-361.09 on 1,324 fills, $26,325 traded.
- **Net:** $225.49, pessimistic $-119.18. That is about $33 per day (pessimistic $-18).
- **Hours with a positive net:** 115 of 189.

- **Open inventory now:** $174.12 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $222.03, pessimistic $-122.64. Inventory at liquidation $170.66 against $174.12 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +45.10% (pessimistic -23.84%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $70.61 (pessimistic $28.82, optimistic $92.53).
- **Fill PnL** (marked to mid): $-45.82 on 152 fills, $4,004 traded.
- **Net:** $24.79, pessimistic $-17.00. That is about $28 per day (pessimistic $-20).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/07 | 10 | 6 | 3.60 | 2.38 | 5.98 | 3.61 | +0.57 | 183 |
| 20261229/08 | 10 | 0 | 2.35 | -2.70 | -0.35 | -1.79 | +nan | 181 |
| 20261229/09 | 11 | 2 | 1.63 | -2.16 | -0.53 | -1.55 | +0.70 | 136 |
| 20261229/10 | 10 | 1 | 2.22 | 0.67 | 2.90 | 1.33 | +0.50 | 180 |
| 20261229/11 | 11 | 2 | 1.21 | 0.36 | 1.57 | 0.68 | -0.25 | 126 |
| 20261229/18 | 9 | 5 | 1.42 | -6.48 | -5.06 | -5.95 | +0.50 | 282 |
| 20261229/19 | 11 | 1 | 1.27 | 2.16 | 3.42 | 2.61 | +1.00 | 233 |
| 20261229/20 | 10 | 2 | 1.24 | -7.73 | -6.49 | -7.21 | +0.07 | 165 |
| 20261229/21 | 11 | 2 | 2.20 | -5.10 | -2.90 | -4.26 | -4.00 | 184 |
| 20261229/22 | 11 | 0 | 2.83 | 0.86 | 3.69 | 1.99 | +nan | 185 |
| 20261229/23 | 11 | 2 | 0.68 | -4.01 | -3.34 | -3.81 | +0.00 | 169 |
| 20261229/23 | 10 | 3 | 0.78 | 1.33 | 2.11 | 1.61 | +0.75 | 177 |
| 20261230/00 | 10 | 1 | 1.49 | -10.04 | -8.56 | -9.36 | +0.50 | 136 |
| 20261230/01 | 10 | 16 | 3.16 | 1.20 | 4.36 | 1.85 | +0.01 | 231 |
| 20261230/02 | 10 | 3 | 3.73 | 2.58 | 6.32 | 3.28 | -0.55 | 232 |
| 20261230/03 | 10 | 3 | 2.57 | -3.39 | -0.82 | -2.61 | -0.76 | 227 |
| 20261230/04 | 10 | 6 | 2.34 | 3.10 | 5.44 | 3.95 | -3.50 | 213 |
| 20261230/04 | 9 | 0 | 0.12 | 0.00 | 0.12 | 0.04 | +nan | 213 |
| 20261230/05 | 9 | 3 | 2.43 | -0.18 | 2.25 | 0.66 | +1.50 | 214 |
| 20261230/06 | 9 | 0 | 1.87 | -0.24 | 1.63 | 0.19 | +nan | 214 |
| 20261230/07 | 9 | 3 | 1.93 | 1.40 | 3.33 | 1.80 | +0.54 | 178 |
| 20261230/08 | 11 | 7 | 3.56 | -0.10 | 3.45 | 1.32 | -0.37 | 202 |
| 20261230/09 | 10 | 2 | 1.56 | 2.95 | 4.51 | 3.51 | +3.00 | 210 |
| 20261230/10 | 9 | 0 | 0.31 | 0.55 | 0.85 | 0.62 | +nan | 211 |
| 20261230/10 | 9 | 2 | 1.05 | 2.43 | 3.48 | 2.84 | -2.50 | 227 |
| 20261230/11 | 9 | 5 | 1.26 | 15.80 | 17.06 | 16.30 | -2.50 | 192 |
| 20261230/12 | 9 | 9 | 2.04 | 6.95 | 8.99 | 7.52 | +0.03 | 154 |
| 20261230/13 | 8 | 4 | 1.90 | -6.25 | -4.34 | -5.64 | -1.96 | 157 |
| 20261230/14 | 9 | 4 | 1.35 | 8.80 | 10.15 | 9.21 | +0.29 | 207 |
| 20261230/15 | 9 | 4 | 1.01 | 0.92 | 1.93 | 1.30 | -0.27 | 248 |
| 20261230/15 | 10 | 0 | 0.27 | -3.60 | -3.33 | -3.53 | +nan | 245 |
| 20261230/16 | 10 | 18 | 2.53 | -6.88 | -4.34 | -5.74 | -0.01 | 321 |
| 20261230/17 | 10 | 15 | 2.26 | -2.68 | -0.43 | -1.74 | -0.30 | 375 |
| 20261230/18 | 9 | 4 | 1.55 | -0.21 | 1.34 | 0.48 | -0.58 | 294 |
| 20261230/19 | 10 | 0 | 1.31 | 0.73 | 2.04 | 1.33 | +nan | 295 |
| 20261230/20 | 9 | 10 | 1.38 | -17.70 | -16.31 | -17.13 | -1.74 | 415 |
| 20261230/21 | 8 | 1 | 0.58 | 3.00 | 3.58 | 3.25 | -2.50 | 336 |
| 20261231/00 | 7 | 0 | 0.47 | -1.00 | -0.53 | -0.85 | +nan | 335 |
| 20261231/01 | 7 | 2 | 0.63 | -14.72 | -14.09 | -14.52 | -5.50 | 134 |
| 20261231/02 | 8 | 7 | 2.10 | 1.26 | 3.36 | 2.06 | +0.13 | 181 |
| 20261231/03 | 9 | 1 | 1.99 | 3.44 | 5.43 | 4.17 | +1.00 | 154 |
| 20261231/04 | 9 | 17 | 9.71 | 10.91 | 20.62 | 14.27 | -0.46 | 241 |
| 20261231/05 | 8 | 16 | 6.93 | -36.42 | -29.49 | -33.21 | -1.47 | 260 |
| 20261231/05 | 9 | 5 | 9.56 | 1.08 | 10.64 | 5.42 | +1.75 | 213 |
| 20261231/06 | 9 | 6 | 12.89 | 2.74 | 15.63 | 8.84 | -1.04 | 207 |
| 20261231/07 | 9 | 15 | 2.22 | -18.13 | -15.92 | -17.34 | -0.48 | 215 |
| 20261231/08 | 10 | 2 | 3.59 | 2.14 | 5.74 | 3.43 | +0.75 | 214 |
| 20261231/09 | 10 | 5 | 2.03 | 1.56 | 3.59 | 2.28 | -2.35 | 174 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 51.19 | -87.92 | -36.73 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.61 | -29.52 | -17.92 |
| Will Donald Trump publicly insult Thomas Massie by January 31, 2027? | 1.24 | -14.00 | -12.76 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.74 | -11.40 | -7.66 |
| US x Cuba effective ceasefire continues through January 22, 2027? | 6.34 | -13.07 | -6.73 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 31.80 | -37.66 | -5.87 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 42.27 | -47.58 | -5.31 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 2.77 | -6.45 | -3.68 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 22.27 | -11.43 | 10.85 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.98 | -2.84 | 12.15 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.54 | -3.12 | 15.42 |
| Will Trump veto the chip export bill? | 22.45 | -1.05 | 21.40 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 12.76 | 11.24 | 24.00 |
| Will Magnus Carlsen win the 2026 FIDE World Blitz Open Championship? | 4.04 | 28.85 | 32.89 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.62 | 18.01 | 37.63 |
| US strike on Cuba by December 31? | 24.95 | 17.38 | 42.32 |