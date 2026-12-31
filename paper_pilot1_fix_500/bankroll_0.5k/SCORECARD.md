# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 272 (234.6 h of data).
- **Reward:** $561.12 (pessimistic $222.82, optimistic $786.10).
- **Fill PnL** (marked to mid): $-259.01 on 1,556 fills, $29,936 traded.
- **Net:** $302.11, pessimistic $-36.19. That is about $31 per day (pessimistic $-4).
- **Hours with a positive net:** 169 of 272.

- **Open inventory now:** $209.68 across 12 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $297.97, pessimistic $-40.33. Inventory at liquidation $205.54 against $209.68 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +60.42% (pessimistic -7.24%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 12 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.3 h of data).
- **Reward:** $67.79 (pessimistic $26.33, optimistic $96.50).
- **Fill PnL** (marked to mid): $-76.39 on 195 fills, $4,391 traded.
- **Net:** $-8.60, pessimistic $-50.06. That is about $-10 per day (pessimistic $-56).
- **Hours with a positive net:** 14 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261231/04 | 9 | 13 | 3.91 | 0.61 | 4.52 | 1.96 | +0.24 | 117 |
| 20261231/05 | 11 | 12 | 5.41 | -2.46 | 2.94 | -0.39 | -1.46 | 204 |
| 20261231/05 | 11 | 1 | 5.02 | 6.69 | 11.71 | 8.68 | +0.00 | 247 |
| 20261231/06 | 11 | 22 | 8.24 | 12.43 | 20.67 | 15.49 | -0.54 | 128 |
| 20261231/07 | 10 | 9 | 6.77 | -15.91 | -9.14 | -12.98 | -0.56 | 204 |
| 20261231/08 | 11 | 9 | 3.32 | 5.70 | 9.02 | 6.86 | -0.43 | 214 |
| 20261231/09 | 11 | 4 | 3.22 | -9.84 | -6.62 | -8.65 | -1.01 | 224 |
| 20261231/10 | 11 | 12 | 3.96 | -16.08 | -12.12 | -14.55 | -1.16 | 226 |
| 20261231/11 | 12 | 21 | 3.68 | -5.59 | -1.91 | -4.23 | -0.18 | 210 |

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
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 12.89 | 2.91 | 15.80 |
| O/U 7.5 Rounds | 18.13 | 3.38 | 21.51 |
| US strike on Cuba by December 31? | 16.80 | 8.20 | 24.99 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 18.42 | 6.84 | 25.26 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 27.28 | 2.32 | 29.60 |
| Will Trump veto the chip export bill? | 22.41 | 21.27 | 43.68 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 15.35 | 30.73 | 46.08 |
| Will Spider-Man die in Avengers: Doomsday? | 18.07 | 62.15 | 80.21 |