# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 305 (262.4 h of data).
- **Reward:** $694.55 (pessimistic $270.60, optimistic $978.77).
- **Fill PnL** (marked to mid): $-302.93 on 2,086 fills, $42,161 traded.
- **Net:** $391.62, pessimistic $-32.34. That is about $36 per day (pessimistic $-3).
- **Hours with a positive net:** 191 of 305.

- **Open inventory now:** $246.64 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $386.29, pessimistic $-37.67. Inventory at liquidation $241.31 against $246.64 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +78.32% (pessimistic -6.47%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 16 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (19.7 h of data).
- **Reward:** $118.70 (pessimistic $42.66, optimistic $172.99).
- **Fill PnL** (marked to mid): $-51.16 on 471 fills, $10,916 traded.
- **Net:** $67.55, pessimistic $-8.50. That is about $82 per day (pessimistic $-10).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261230/20 | 10 | 9 | 1.34 | -16.42 | -15.08 | -15.84 | -2.26 | 323 |
| 20261230/21 | 10 | 4 | 0.60 | 2.02 | 2.62 | 2.28 | +0.19 | 306 |
| 20261231/00 | 8 | 0 | 0.54 | -0.03 | 0.51 | 0.15 | +nan | 306 |
| 20261231/01 | 8 | 3 | 0.57 | -12.78 | -12.20 | -12.59 | -1.25 | 118 |
| 20261231/02 | 10 | 13 | 2.13 | 0.00 | 2.13 | 0.81 | +0.17 | 172 |
| 20261231/03 | 11 | 11 | 2.07 | -12.01 | -9.94 | -11.43 | +0.37 | 358 |
| 20261231/04 | 9 | 13 | 3.91 | 0.61 | 4.52 | 1.96 | +0.24 | 117 |
| 20261231/05 | 11 | 12 | 5.41 | -2.46 | 2.94 | -0.39 | -1.46 | 204 |
| 20261231/05 | 11 | 1 | 5.02 | 6.69 | 11.71 | 8.68 | +0.00 | 247 |
| 20261231/06 | 11 | 22 | 8.24 | 12.43 | 20.67 | 15.49 | -0.54 | 128 |
| 20261231/07 | 10 | 9 | 6.77 | -15.91 | -9.14 | -12.98 | -0.56 | 204 |
| 20261231/08 | 11 | 9 | 3.32 | 5.70 | 9.02 | 6.86 | -0.43 | 214 |
| 20261231/09 | 11 | 4 | 3.22 | -9.84 | -6.62 | -8.65 | -1.01 | 224 |
| 20261231/10 | 11 | 12 | 3.96 | -16.08 | -12.12 | -14.55 | -1.16 | 226 |
| 20261231/11 | 12 | 21 | 3.68 | -5.59 | -1.91 | -4.23 | -0.18 | 210 |
| 20261231/12 | 12 | 4 | 2.00 | -0.53 | 1.47 | 0.21 | +0.66 | 256 |
| 20261231/13 | 12 | 17 | 1.28 | 4.13 | 5.41 | 4.56 | -1.39 | 147 |
| 20261231/14 | 12 | 0 | 0.93 | 1.00 | 1.93 | 1.27 | +nan | 148 |
| 20261231/15 | 13 | 4 | 1.19 | -1.00 | 0.19 | -0.62 | -0.50 | 147 |
| 20261231/16 | 13 | 0 | 0.68 | 0.50 | 1.18 | 0.70 | +nan | 148 |
| 20261231/16 | 13 | 2 | 0.67 | -0.61 | 0.06 | -0.41 | +0.84 | 177 |
| 20261231/17 | 13 | 11 | 1.98 | 8.61 | 10.60 | 9.38 | +0.74 | 214 |
| 20261231/18 | 13 | 13 | 1.73 | 2.66 | 4.39 | 3.32 | +0.64 | 110 |
| 20261231/19 | 12 | 8 | 4.25 | -7.52 | -3.27 | -6.05 | -3.18 | 130 |
| 20261231/20 | 13 | 27 | 10.89 | -12.35 | -1.46 | -8.55 | +1.01 | 185 |
| 20261231/21 | 12 | 17 | 6.10 | 1.65 | 7.75 | 3.74 | +0.43 | 243 |
| 20261231/21 | 13 | 2 | 1.19 | -3.05 | -1.86 | -2.64 | +0.20 | 243 |
| 20261231/22 | 12 | 37 | 5.03 | 8.16 | 13.19 | 9.86 | -0.06 | 163 |
| 20261231/23 | 13 | 67 | 18.55 | 9.03 | 27.58 | 15.86 | +0.48 | 132 |
| 20270101/00 | 13 | 12 | 7.69 | -11.04 | -3.35 | -8.34 | -0.56 | 226 |
| 20270101/01 | 13 | 7 | 3.86 | 4.02 | 7.89 | 5.20 | +0.71 | 176 |
| 20270101/02 | 15 | 17 | 3.79 | -19.17 | -15.38 | -17.92 | -0.99 | 159 |
| 20270101/03 | 14 | 3 | 1.43 | -0.35 | 1.08 | 0.13 | -2.50 | 159 |
| 20270101/09 | 13 | 2 | 0.52 | -2.98 | -2.46 | -2.82 | -0.27 | 153 |
| 20270101/10 | 12 | 16 | 3.38 | -1.26 | 2.11 | -0.12 | +0.18 | 225 |
| 20270101/11 | 11 | 1 | 1.57 | -4.61 | -3.04 | -4.10 | +1.00 | 199 |
| 20270101/12 | 12 | 5 | 1.52 | 5.18 | 6.70 | 5.71 | +1.00 | 178 |
| 20270101/13 | 13 | 3 | 2.05 | -6.61 | -4.56 | -5.95 | -1.18 | 175 |
| 20270101/14 | 13 | 7 | 4.27 | -10.23 | -5.96 | -8.76 | +0.46 | 193 |
| 20270101/15 | 12 | 7 | 1.82 | 3.41 | 5.23 | 4.06 | +0.10 | 154 |
| 20270101/15 | 13 | 6 | 4.03 | 6.29 | 10.32 | 7.91 | +0.34 | 193 |
| 20270101/16 | 14 | 31 | 8.25 | -0.72 | 7.53 | 2.31 | -0.10 | 122 |
| 20270101/17 | 14 | 13 | 4.13 | 6.10 | 10.23 | 7.60 | +0.92 | 151 |
| 20270101/18 | 15 | 34 | 8.70 | 8.11 | 16.80 | 11.64 | +0.19 | 186 |
| 20270101/19 | 16 | 28 | 6.03 | -1.09 | 4.94 | 1.18 | -0.15 | 212 |
| 20270101/20 | 16 | 20 | 3.36 | -29.46 | -26.10 | -28.29 | -0.80 | 144 |
| 20270101/20 | 16 | 14 | 1.70 | -4.78 | -3.08 | -4.15 | +0.30 | 183 |
| 20270101/21 | 16 | 95 | 8.85 | 4.58 | 13.44 | 7.94 | -0.13 | 247 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US x Iran effective ceasefire continues through January 8, 2027? | 2.38 | -26.75 | -24.37 |
| Will Paul win by KO/TKO/DQ? | 5.26 | -29.11 | -23.85 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.55 | -26.27 | -20.72 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 8.35 | -23.92 | -15.57 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | -15.60 | -13.57 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -14.20 | -13.45 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 15.72 | -28.71 | -12.99 |
| Will Donald Trump publicly insult Thomas Massie by January 31, 2027? | 1.41 | -14.00 | -12.59 |
| US strike on Cuba by December 31? | 16.80 | 8.20 | 24.99 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 18.42 | 6.84 | 25.26 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 27.28 | 2.32 | 29.60 |
| Israel x Iran ceasefire continues through January 1, 2027? | 18.19 | 16.89 | 35.08 |
| Will Trump veto the chip export bill? | 22.41 | 21.27 | 43.68 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.35 | 30.73 | 46.08 |
| Israel x Iran ceasefire continues through January 2, 2027? | 49.45 | 17.36 | 66.81 |
| Will Spider-Man die in Avengers: Doomsday? | 18.07 | 62.15 | 80.21 |