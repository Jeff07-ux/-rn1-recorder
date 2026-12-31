# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 263 (226.5 h of data).
- **Reward:** $517.59 (pessimistic $206.19, optimistic $722.61).
- **Fill PnL** (marked to mid): $-234.55 on 1,453 fills, $27,429 traded.
- **Net:** $283.04, pessimistic $-28.37. That is about $30 per day (pessimistic $-3).
- **Hours with a positive net:** 164 of 263.

- **Open inventory now:** $358.33 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $277.94, pessimistic $-33.47. Inventory at liquidation $353.23 against $358.33 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +56.61% (pessimistic -5.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,100 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.4 h of data).
- **Reward:** $33.81 (pessimistic $13.07, optimistic $44.35).
- **Fill PnL** (marked to mid): $-51.99 on 101 fills, $2,022 traded.
- **Net:** $-18.18, pessimistic $-38.92. That is about $-21 per day (pessimistic $-46).
- **Hours with a positive net:** 16 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261229/01 | 10 | 1 | 0.91 | -0.74 | 0.17 | -0.40 | -5.50 | 167 |
| 20261229/02 | 11 | 2 | 1.15 | -1.09 | 0.05 | -0.67 | -1.50 | 171 |
| 20261229/03 | 12 | 1 | 2.00 | -1.74 | 0.26 | -1.00 | -1.00 | 164 |
| 20261229/04 | 13 | 11 | 9.00 | 2.54 | 11.54 | 5.88 | +0.15 | 217 |
| 20261229/05 | 12 | 10 | 6.26 | -11.54 | -5.29 | -9.21 | +0.20 | 308 |
| 20261229/05 | 12 | 0 | 0.13 | 0.00 | 0.13 | 0.05 | +nan | 308 |
| 20261229/06 | 12 | 10 | 1.67 | 0.18 | 1.85 | 0.76 | +0.28 | 259 |
| 20261229/07 | 11 | 6 | 3.31 | 1.33 | 4.64 | 2.39 | +0.26 | 105 |
| 20261229/08 | 12 | 0 | 2.21 | -0.29 | 1.92 | 0.58 | +nan | 104 |
| 20261229/09 | 13 | 4 | 0.93 | -0.94 | -0.00 | -0.64 | -2.01 | 134 |
| 20261229/10 | 14 | 1 | 1.00 | -0.79 | 0.21 | -0.41 | +2.00 | 133 |
| 20261229/11 | 14 | 1 | 0.63 | -0.63 | -0.00 | -0.39 | -1.00 | 145 |
| 20261229/18 | 11 | 5 | 0.61 | -1.58 | -0.96 | -1.40 | +0.80 | 184 |
| 20261229/19 | 12 | 3 | 1.02 | -1.27 | -0.25 | -0.87 | +0.48 | 119 |
| 20261229/20 | 11 | 0 | 0.86 | 1.15 | 2.00 | 1.54 | +nan | 120 |
| 20261229/21 | 11 | 2 | 1.18 | -3.28 | -2.10 | -2.83 | -4.00 | 140 |
| 20261229/22 | 11 | 0 | 1.91 | -0.17 | 1.74 | 0.56 | +nan | 140 |
| 20261229/23 | 11 | 3 | 0.82 | -0.42 | 0.40 | -0.10 | +0.00 | 224 |
| 20261229/23 | 9 | 1 | 0.47 | 1.19 | 1.66 | 1.37 | +0.50 | 158 |
| 20261230/00 | 10 | 2 | 1.38 | -10.35 | -8.97 | -9.71 | +0.76 | 131 |
| 20261230/01 | 10 | 5 | 1.92 | -8.23 | -6.30 | -7.42 | -1.21 | 220 |
| 20261230/02 | 9 | 0 | 1.19 | -0.29 | 0.90 | 0.01 | +nan | 219 |
| 20261230/03 | 10 | 2 | 0.77 | 0.43 | 1.19 | 0.66 | +0.07 | 222 |
| 20261230/04 | 10 | 7 | 2.45 | 9.03 | 11.48 | 9.99 | -2.00 | 221 |
| 20261230/04 | 9 | 0 | 0.10 | 0.00 | 0.10 | 0.04 | +nan | 221 |
| 20261230/05 | 9 | 2 | 2.26 | -1.04 | 1.21 | -0.27 | +1.50 | 222 |
| 20261230/06 | 9 | 0 | 0.66 | 0.04 | 0.70 | 0.25 | +nan | 222 |
| 20261230/07 | 9 | 2 | 0.55 | 3.08 | 3.63 | 3.22 | +1.00 | 196 |
| 20261230/08 | 11 | 5 | 2.63 | -2.89 | -0.26 | -1.77 | +0.06 | 168 |
| 20261230/09 | 11 | 0 | 1.08 | -2.16 | -1.08 | -1.85 | +nan | 166 |
| 20261230/10 | 10 | 0 | 0.29 | 0.00 | 0.29 | 0.05 | +nan | 166 |
| 20261230/10 | 10 | 0 | 0.63 | 3.36 | 3.99 | 3.53 | +nan | 169 |
| 20261230/11 | 10 | 0 | 1.35 | -0.45 | 0.91 | 0.12 | +nan | 169 |
| 20261230/12 | 10 | 7 | 0.84 | -0.19 | 0.65 | 0.01 | +0.52 | 110 |
| 20261230/13 | 9 | 4 | 1.36 | -4.53 | -3.18 | -4.13 | -4.60 | 106 |
| 20261230/14 | 10 | 2 | 1.57 | 5.87 | 7.44 | 6.43 | -0.50 | 116 |
| 20261230/15 | 11 | 5 | 1.22 | -1.08 | 0.14 | -0.61 | -0.24 | 155 |
| 20261230/15 | 12 | 0 | 0.59 | -3.04 | -2.45 | -2.85 | +nan | 152 |
| 20261230/16 | 12 | 19 | 3.97 | -0.06 | 3.91 | 1.89 | -0.07 | 233 |
| 20261230/17 | 12 | 9 | 2.81 | -10.25 | -7.44 | -8.99 | -1.03 | 270 |
| 20261230/18 | 11 | 4 | 1.97 | -1.58 | 0.39 | -0.83 | -0.49 | 351 |
| 20261230/19 | 10 | 2 | 2.68 | 2.15 | 4.83 | 3.48 | +0.25 | 286 |
| 20261230/20 | 10 | 9 | 1.34 | -16.42 | -15.08 | -15.84 | -2.26 | 323 |
| 20261230/21 | 10 | 4 | 0.60 | 2.02 | 2.62 | 2.28 | +0.19 | 306 |
| 20261231/00 | 8 | 0 | 0.54 | -0.03 | 0.51 | 0.15 | +nan | 306 |
| 20261231/01 | 8 | 3 | 0.57 | -12.78 | -12.20 | -12.59 | -1.25 | 118 |
| 20261231/02 | 10 | 13 | 2.13 | 0.00 | 2.13 | 0.81 | +0.17 | 172 |
| 20261231/03 | 11 | 11 | 2.07 | -12.01 | -9.94 | -11.43 | +0.37 | 358 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Paul win by KO/TKO/DQ? | 5.26 | -29.11 | -23.85 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.55 | -26.27 | -20.72 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 8.35 | -23.92 | -15.57 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | -15.60 | -13.57 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -14.20 | -13.45 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 15.72 | -28.71 | -12.99 |
| Will Donald Trump publicly insult Thomas Massie by January 31, 2027? | 1.41 | -14.00 | -12.59 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 2.19 | -10.18 | -7.99 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 7.19 | 10.52 | 17.71 |
| O/U 7.5 Rounds | 18.13 | 3.38 | 21.51 |
| US strike on Cuba by December 31? | 16.80 | 8.20 | 24.99 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 18.42 | 6.84 | 25.26 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 27.28 | 2.32 | 29.60 |
| Will Trump veto the chip export bill? | 22.41 | 21.27 | 43.68 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.35 | 30.73 | 46.08 |
| Will Spider-Man die in Avengers: Doomsday? | 18.07 | 62.15 | 80.21 |