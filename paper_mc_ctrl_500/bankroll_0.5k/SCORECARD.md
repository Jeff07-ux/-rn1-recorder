# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 105 (91.0 h of data).
- **Reward:** $252.12 (pessimistic $109.08, optimistic $336.78).
- **Fill PnL** (marked to mid): $-155.45 on 608 fills, $11,156 traded.
- **Net:** $96.67, pessimistic $-46.37. That is about $26 per day (pessimistic $-12).
- **Hours with a positive net:** 61 of 105.

- **Open inventory now:** $146.52 across 16 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $88.71, pessimistic $-54.33. Inventory at liquidation $138.56 against $146.52 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +19.33% (pessimistic -9.27%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 15 markets with about $2,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.1 h of data).
- **Reward:** $42.35 (pessimistic $17.27, optimistic $52.83).
- **Fill PnL** (marked to mid): $-29.15 on 244 fills, $3,642 traded.
- **Net:** $13.20, pessimistic $-11.88. That is about $15 per day (pessimistic $-14).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261226/00 | 10 | 3 | 1.83 | 9.74 | 11.57 | 10.17 | -0.93 | 186 |
| 20261226/01 | 9 | 34 | 3.86 | 6.35 | 10.21 | 7.79 | +0.21 | 124 |
| 20261226/02 | 11 | 20 | 4.73 | -6.16 | -1.42 | -4.06 | -0.50 | 244 |
| 20261226/03 | 11 | 5 | 2.33 | 0.40 | 2.73 | 1.36 | +0.52 | 228 |
| 20261226/04 | 11 | 0 | 0.43 | -2.10 | -1.67 | -1.92 | +nan | 226 |
| 20261226/04 | 11 | 0 | 1.17 | -0.71 | 0.46 | -0.26 | +nan | 225 |
| 20261226/05 | 11 | 7 | 3.09 | -7.68 | -4.59 | -6.42 | -1.89 | 198 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| US strike on Cuba by December 31? | 10.65 | -34.39 | -23.74 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 15.02 | -33.52 | -18.50 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.20 | -20.34 | -16.14 |
| Will Trump veto the chip export bill? | 22.29 | -35.68 | -13.39 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 14.05 | -22.18 | -8.13 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.77 | -6.45 | -4.68 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 4.78 | -8.01 | -3.23 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 1.85 | -5.02 | -3.17 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.01 | 0.00 | 5.01 |
| Will no Fed rate cuts happen in 2027? | 3.29 | 2.00 | 5.29 |
| Will Sheikh Hasina return to Bangladesh by March 31, 2027? | 5.16 | 0.60 | 5.75 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 6.74 | 2.34 | 9.08 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.44 | -3.12 | 15.32 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 20.43 | -2.57 | 17.85 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 9.29 | 12.74 | 22.03 |
| O/U 7.5 Rounds | 2.74 | 72.23 | 74.97 |