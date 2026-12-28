# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 118 (102.1 h of data).
- **Reward:** $299.84 (pessimistic $122.16, optimistic $385.43).
- **Fill PnL** (marked to mid): $-127.05 on 730 fills, $13,730 traded.
- **Net:** $172.79, pessimistic $-4.89. That is about $41 per day (pessimistic $-1).
- **Hours with a positive net:** 71 of 118.

- **Open inventory now:** $211.37 across 13 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $168.53, pessimistic $-9.15. Inventory at liquidation $207.11 against $211.37 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +34.56% (pessimistic -0.98%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 14 markets with about $1,600 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.2 h of data).
- **Reward:** $81.21 (pessimistic $27.24, optimistic $88.65).
- **Fill PnL** (marked to mid): $20.85 on 332 fills, $5,730 traded.
- **Net:** $102.06, pessimistic $48.09. That is about $115 per day (pessimistic $54).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261228/01 | 15 | 4 | 2.69 | 1.91 | 4.60 | 3.12 | +1.40 | 135 |
| 20261228/02 | 14 | 0 | 0.14 | -1.27 | -1.13 | -1.23 | +nan | 134 |
| 20261228/08 | 12 | 19 | 3.87 | 5.90 | 9.77 | 7.21 | -0.45 | 140 |
| 20261228/09 | 12 | 15 | 2.31 | -6.06 | -3.76 | -5.21 | -0.17 | 117 |
| 20261228/10 | 13 | 7 | 2.95 | 13.72 | 16.67 | 14.77 | +2.07 | 142 |
| 20261228/11 | 14 | 14 | 9.18 | -4.18 | 5.00 | -0.83 | -0.38 | 211 |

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
| Will the US Section 232 tariff rate on Canadian primary aluminum be >20-40% on D | 2.62 | -5.50 | -2.89 |
| Will Sheikh Hasina return to Bangladesh by March 31, 2027? | 6.28 | 0.60 | 6.88 |
| Israel x Iran ceasefire continues through January 31, 2027? | 0.94 | 11.57 | 12.51 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.44 | -3.12 | 15.32 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 20.43 | -2.57 | 17.85 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 25.93 | -4.10 | 21.82 |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 14.75 | 14.77 | 29.52 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 13.99 | 20.01 | 34.00 |
| O/U 7.5 Rounds | 2.74 | 72.23 | 74.97 |