# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 112 (97.0 h of data).
- **Reward:** $278.71 (pessimistic $114.35, optimistic $353.60).
- **Fill PnL** (marked to mid): $-137.07 on 671 fills, $12,339 traded.
- **Net:** $141.64, pessimistic $-22.72. That is about $35 per day (pessimistic $-6).
- **Hours with a positive net:** 67 of 112.

- **Open inventory now:** $162.72 across 15 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $134.13, pessimistic $-30.23. Inventory at liquidation $155.21 against $162.72 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +28.33% (pessimistic -4.54%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $1,800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $64.18 (pessimistic $20.89, optimistic $62.89).
- **Fill PnL** (marked to mid): $0.84 on 288 fills, $4,469 traded.
- **Net:** $65.02, pessimistic $21.72. That is about $74 per day (pessimistic $25).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/06 | 12 | 6 | 2.99 | -1.88 | 1.11 | -0.64 | -0.22 | 183 |
| 20261226/07 | 12 | 23 | 3.01 | -4.12 | -1.12 | -2.85 | -1.07 | 188 |
| 20261226/08 | 12 | 10 | 2.36 | -6.81 | -4.45 | -5.84 | -0.47 | 234 |
| 20261226/09 | 10 | 7 | 2.19 | 2.70 | 4.89 | 3.45 | -0.34 | 132 |
| 20261226/09 | 11 | 0 | 0.21 | -0.10 | 0.11 | -0.02 | +nan | 132 |
| 20261226/10 | 10 | 0 | 1.57 | 0.73 | 2.30 | 1.31 | +nan | 133 |
| 20261226/11 | 12 | 2 | 1.33 | -0.33 | 1.00 | 0.16 | +1.11 | 192 |
| 20261226/12 | 12 | 1 | 0.82 | -42.79 | -41.96 | -42.49 | -16.50 | 312 |
| 20261226/13 | 10 | 14 | 1.05 | 3.85 | 4.90 | 4.25 | -4.81 | 144 |
| 20261226/14 | 12 | 10 | 2.12 | 1.35 | 3.48 | 2.23 | +0.36 | 152 |
| 20261226/15 | 12 | 0 | 0.13 | -0.15 | -0.02 | -0.10 | +nan | 152 |
| 20261226/15 | 12 | 9 | 1.42 | 0.20 | 1.62 | 0.81 | -1.25 | 189 |
| 20261226/16 | 13 | 9 | 1.15 | 12.12 | 13.27 | 12.65 | -2.45 | 235 |
| 20261226/17 | 13 | 9 | 2.98 | 7.90 | 10.88 | 9.19 | -0.17 | 205 |
| 20261226/18 | 11 | 9 | 0.65 | -2.93 | -2.28 | -2.71 | +0.48 | 199 |
| 20261226/19 | 12 | 12 | 1.56 | 5.32 | 6.88 | 6.06 | +0.48 | 173 |
| 20261226/20 | 12 | 1 | 0.62 | 0.44 | 1.05 | 0.69 | +1.00 | 161 |
| 20261226/23 | 13 | 4 | 0.59 | -5.51 | -4.91 | -5.28 | +0.23 | 217 |
| 20261227/00 | 12 | 2 | 0.56 | 1.00 | 1.56 | 1.18 | -2.88 | 98 |
| 20261227/01 | 15 | 1 | 0.48 | 1.24 | 1.71 | 1.40 | +0.50 | 97 |
| 20261227/02 | 14 | 5 | 0.96 | 1.29 | 2.25 | 1.64 | +0.50 | 167 |
| 20261227/03 | 15 | 5 | 1.09 | -2.73 | -1.64 | -2.39 | -0.54 | 198 |
| 20261227/04 | 15 | 1 | 0.39 | -6.23 | -5.84 | -6.10 | +0.50 | 183 |
| 20261227/04 | 16 | 1 | 0.67 | -0.66 | 0.02 | -0.40 | +0.50 | 179 |
| 20261227/05 | 15 | 5 | 0.92 | 3.42 | 4.34 | 3.71 | -0.19 | 203 |
| 20261227/06 | 15 | 4 | 0.84 | -8.81 | -7.97 | -8.47 | -1.43 | 210 |
| 20261227/07 | 15 | 1 | 0.71 | 1.98 | 2.69 | 2.25 | -0.00 | 209 |
| 20261227/08 | 15 | 3 | 1.00 | -3.64 | -2.64 | -3.28 | -0.14 | 225 |
| 20261227/09 | 14 | 2 | 0.60 | -2.48 | -1.87 | -2.28 | +0.25 | 234 |
| 20261227/09 | 13 | 0 | 0.02 | -0.47 | -0.44 | -0.46 | +nan | 234 |
| 20261227/10 | 0 | 0 | 0.00 | -0.28 | -0.28 | -0.28 | +nan | 233 |
| 20261227/10 | 15 | 3 | 1.04 | 3.78 | 4.82 | 4.11 | -2.00 | 235 |
| 20261227/11 | 14 | 8 | 1.08 | -2.76 | -1.67 | -2.38 | -0.80 | 186 |
| 20261227/12 | 15 | 15 | 2.66 | 18.22 | 20.88 | 19.27 | +0.75 | 295 |
| 20261227/13 | 16 | 36 | 3.62 | -8.87 | -5.24 | -7.42 | +0.21 | 244 |
| 20261227/14 | 15 | 42 | 6.67 | -2.71 | 3.96 | 0.12 | -0.00 | 252 |
| 20261227/15 | 15 | 8 | 5.51 | 2.71 | 8.22 | 5.51 | +1.04 | 204 |
| 20261227/15 | 16 | 27 | 4.17 | -15.07 | -10.90 | -12.98 | +0.15 | 140 |
| 20261227/16 | 15 | 22 | 3.06 | -6.41 | -3.36 | -5.22 | +0.61 | 175 |
| 20261227/17 | 16 | 26 | 2.77 | 11.76 | 14.54 | 12.66 | -0.06 | 170 |
| 20261227/18 | 15 | 23 | 2.89 | -7.92 | -5.03 | -6.78 | -0.40 | 147 |
| 20261227/19 | 14 | 16 | 22.03 | -0.63 | 21.39 | 3.15 | -0.41 | 155 |
| 20261227/20 | 16 | 14 | 1.28 | 8.24 | 9.52 | 8.69 | -1.95 | 201 |
| 20261227/20 | 14 | 1 | 0.03 | 0.01 | 0.04 | 0.02 | +3.00 | 196 |
| 20261227/21 | 16 | 5 | 0.31 | 3.81 | 4.12 | 3.93 | +1.10 | 155 |
| 20261227/22 | 16 | 5 | 1.09 | -0.74 | 0.36 | -0.48 | -1.89 | 163 |
| 20261227/23 | 15 | 12 | 0.85 | 14.84 | 15.68 | 15.14 | -0.85 | 164 |
| 20261228/00 | 15 | 10 | 1.01 | -7.15 | -6.14 | -6.79 | +0.50 | 163 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US strike on Cuba by December 31? | 10.65 | -34.39 | -23.74 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.02 | -33.52 | -18.50 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.20 | -20.34 | -16.14 |
| Will Trump veto the chip export bill? | 22.29 | -35.68 | -13.39 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 14.05 | -22.18 | -8.13 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.77 | -6.45 | -4.68 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 2.26 | -6.68 | -4.42 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 4.78 | -8.01 | -3.23 |
| Will Sheikh Hasina return to Bangladesh by March 31, 2027? | 5.50 | 0.60 | 6.10 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 6.83 | 1.90 | 8.73 |
| Israel x Iran ceasefire continues through January 31, 2027? | 0.91 | 11.57 | 12.48 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.44 | -3.12 | 15.32 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 20.43 | -2.57 | 17.85 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 25.93 | -4.10 | 21.82 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 12.86 | 19.54 | 32.40 |
| O/U 7.5 Rounds | 2.74 | 72.23 | 74.97 |