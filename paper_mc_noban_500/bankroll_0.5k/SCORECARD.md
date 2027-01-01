# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 217 (187.0 h of data).
- **Reward:** $702.93 (pessimistic $285.82, optimistic $970.67).
- **Fill PnL** (marked to mid): $-456.40 on 1,622 fills, $33,177 traded.
- **Net:** $246.53, pessimistic $-170.58. That is about $32 per day (pessimistic $-22).
- **Hours with a positive net:** 130 of 217.

- **Open inventory now:** $116.01 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $244.77, pessimistic $-172.34. Inventory at liquidation $114.25 against $116.01 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +49.31% (pessimistic -34.12%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 13 markets with about $1,300 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.7 h of data).
- **Reward:** $103.97 (pessimistic $39.06, optimistic $145.64).
- **Fill PnL** (marked to mid): $-85.89 on 273 fills, $6,307 traded.
- **Net:** $18.08, pessimistic $-46.83. That is about $22 per day (pessimistic $-57).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/10 | 10 | 7 | 4.49 | -8.07 | -3.58 | -6.33 | -1.21 | 237 |
| 20261231/11 | 11 | 7 | 3.90 | -5.67 | -1.77 | -4.10 | -0.91 | 228 |
| 20261231/12 | 11 | 5 | 2.02 | -0.70 | 1.32 | 0.06 | +0.82 | 242 |
| 20261231/13 | 10 | 6 | 1.97 | 5.01 | 6.99 | 5.79 | -0.30 | 244 |
| 20261231/14 | 11 | 3 | 2.03 | 2.39 | 4.42 | 3.08 | +2.02 | 281 |
| 20261231/15 | 12 | 9 | 2.27 | -4.38 | -2.11 | -3.59 | -2.06 | 289 |
| 20261231/16 | 12 | 5 | 1.15 | -2.18 | -1.02 | -1.80 | +0.40 | 278 |
| 20261231/16 | 13 | 2 | 1.91 | -1.77 | 0.14 | -0.75 | +0.61 | 294 |
| 20261231/17 | 12 | 17 | 2.97 | 4.23 | 7.20 | 6.27 | +0.89 | 348 |
| 20261231/18 | 12 | 8 | 2.20 | -4.06 | -1.86 | -3.16 | +0.08 | 184 |
| 20261231/19 | 12 | 17 | 6.88 | 3.85 | 10.73 | 6.44 | -2.54 | 181 |
| 20261231/20 | 14 | 25 | 9.42 | 0.64 | 10.05 | 3.85 | +0.93 | 147 |
| 20261231/21 | 13 | 13 | 8.50 | -14.30 | -5.80 | -11.07 | -0.57 | 223 |
| 20261231/21 | 13 | 2 | 1.16 | -0.20 | 0.96 | 0.21 | +0.37 | 228 |
| 20261231/22 | 12 | 7 | 6.12 | -2.17 | 3.95 | -0.06 | +1.66 | 192 |
| 20261231/23 | 13 | 21 | 12.25 | 15.58 | 27.82 | 19.82 | +1.78 | 203 |
| 20270101/00 | 13 | 23 | 8.98 | -43.78 | -34.80 | -40.27 | -0.54 | 223 |
| 20270101/01 | 13 | 24 | 7.14 | 8.29 | 15.43 | 10.96 | +0.21 | 188 |
| 20270101/02 | 14 | 3 | 3.38 | -5.54 | -2.15 | -4.38 | -0.17 | 216 |
| 20270101/03 | 13 | 0 | 0.94 | -3.12 | -2.19 | -2.80 | +nan | 213 |
| 20270101/09 | 12 | 1 | 0.31 | -12.60 | -12.29 | -12.50 | -0.50 | 191 |
| 20270101/10 | 12 | 22 | 3.65 | -0.88 | 2.77 | 0.36 | +0.27 | 213 |
| 20270101/11 | 11 | 5 | 1.85 | -0.23 | 1.62 | 0.42 | +0.66 | 232 |
| 20270101/12 | 13 | 1 | 1.11 | -2.06 | -0.95 | -1.67 | +1.00 | 229 |
| 20270101/13 | 13 | 15 | 5.21 | -8.64 | -3.43 | -6.62 | -1.24 | 235 |
| 20270101/14 | 12 | 21 | 6.28 | -14.69 | -8.41 | -12.43 | -1.41 | 264 |
| 20270101/15 | 13 | 13 | 2.61 | 1.15 | 3.75 | 2.10 | -0.14 | 212 |
| 20270101/15 | 13 | 16 | 5.66 | -1.42 | 4.24 | 0.74 | -0.67 | 116 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 51.19 | -87.92 | -36.73 |
| US x Iran effective ceasefire continues through January 2, 2027? | 14.86 | -35.80 | -20.94 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 35.93 | -54.45 | -18.52 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.61 | -29.52 | -17.92 |
| Next Grok Model (4.8+) released by January 7, 2027? | 6.00 | -22.78 | -16.77 |
| Will Donald Trump publicly insult Thomas Massie by January 31, 2027? | 1.24 | -14.00 | -12.76 |
| US x Cuba effective ceasefire continues through January 22, 2027? | 9.67 | -19.85 | -10.18 |
| US x Iran effective ceasefire continues through January 3, 2027? | 6.56 | -16.32 | -9.76 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.54 | -3.12 | 15.42 |
| US x Cuba effective ceasefire continues through January 31, 2027? | 27.16 | -9.45 | 17.71 |
| Israel x Iran ceasefire continues through January 1, 2027? | 13.55 | 7.77 | 21.32 |
| Will Trump veto the chip export bill? | 22.45 | -1.05 | 21.40 |
| Will Magnus Carlsen win the 2026 FIDE World Blitz Open Championship? | 4.04 | 28.85 | 32.89 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.62 | 18.01 | 37.63 |
| US strike on Cuba by December 31? | 24.95 | 17.38 | 42.32 |
| Israel x Iran ceasefire continues through January 2, 2027? | 33.42 | 15.39 | 48.81 |