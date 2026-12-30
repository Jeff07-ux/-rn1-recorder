# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 160 (137.9 h of data).
- **Reward:** $506.74 (pessimistic $210.21, optimistic $702.06).
- **Fill PnL** (marked to mid): $-319.81 on 1,160 fills, $21,973 traded.
- **Net:** $186.93, pessimistic $-109.61. That is about $33 per day (pessimistic $-19).
- **Hours with a positive net:** 95 of 160.

- **Open inventory now:** $214.30 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $182.19, pessimistic $-114.35. Inventory at liquidation $209.56 against $214.30 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +37.39% (pessimistic -21.92%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $70.39 (pessimistic $24.74, optimistic $100.19).
- **Fill PnL** (marked to mid): $-46.76 on 90 fills, $2,298 traded.
- **Net:** $23.64, pessimistic $-22.02. That is about $28 per day (pessimistic $-26).
- **Hours with a positive net:** 15 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261228/01 | 8 | 16 | 4.76 | -7.36 | -2.60 | -5.32 | +0.67 | 301 |
| 20261228/02 | 8 | 5 | 0.32 | 0.01 | 0.34 | 0.12 | -0.32 | 222 |
| 20261228/08 | 6 | 22 | 3.47 | -13.31 | -9.84 | -12.15 | -1.90 | 199 |
| 20261228/09 | 8 | 16 | 2.72 | -10.04 | -7.32 | -8.94 | -0.25 | 167 |
| 20261228/10 | 7 | 10 | 3.58 | 9.61 | 13.18 | 10.89 | +1.95 | 185 |
| 20261228/11 | 9 | 25 | 6.41 | -11.29 | -4.88 | -8.90 | -0.86 | 158 |
| 20261228/12 | 9 | 8 | 7.81 | 5.11 | 12.92 | 8.29 | -1.51 | 240 |
| 20261228/13 | 9 | 2 | 1.18 | -4.70 | -3.52 | -4.26 | -4.05 | 218 |
| 20261228/13 | 9 | 0 | 0.71 | -0.73 | -0.02 | -0.46 | +nan | 218 |
| 20261228/14 | 9 | 0 | 1.28 | -2.98 | -1.70 | -2.49 | +nan | 182 |
| 20261228/15 | 10 | 5 | 1.12 | -11.22 | -10.10 | -10.80 | +0.05 | 180 |
| 20261228/16 | 10 | 9 | 1.73 | -6.15 | -4.42 | -5.35 | -2.08 | 245 |
| 20261228/17 | 10 | 13 | 3.03 | 8.99 | 12.02 | 10.17 | -2.87 | 75 |
| 20261228/18 | 12 | 11 | 4.57 | -17.96 | -13.39 | -16.17 | -5.62 | 103 |
| 20261228/19 | 10 | 0 | 0.98 | -1.54 | -0.55 | -1.07 | +nan | 101 |
| 20261228/19 | 9 | 6 | 6.92 | 0.61 | 7.53 | 3.75 | -1.49 | 88 |
| 20261228/20 | 10 | 2 | 5.71 | -1.31 | 4.40 | 1.05 | -0.50 | 105 |
| 20261228/21 | 10 | 1 | 2.89 | -1.63 | 1.26 | -0.31 | -1.00 | 110 |
| 20261228/22 | 9 | 4 | 6.18 | -2.14 | 4.03 | 0.67 | -0.63 | 116 |
| 20261228/23 | 9 | 5 | 6.59 | 1.01 | 7.60 | 3.95 | -2.00 | 134 |
| 20261229/00 | 8 | 9 | 3.43 | 0.27 | 3.71 | 1.63 | +0.77 | 249 |
| 20261229/00 | 9 | 3 | 2.08 | 3.72 | 5.79 | 4.58 | -2.77 | 219 |
| 20261229/01 | 8 | 4 | 1.98 | 2.08 | 4.06 | 2.81 | -4.98 | 168 |
| 20261229/02 | 9 | 2 | 1.43 | -0.39 | 1.04 | 0.16 | -1.50 | 173 |
| 20261229/03 | 10 | 6 | 4.57 | -2.71 | 1.86 | -0.98 | -1.52 | 169 |
| 20261229/04 | 11 | 8 | 14.17 | 0.18 | 14.36 | 5.91 | -0.99 | 211 |
| 20261229/05 | 10 | 5 | 10.18 | -14.65 | -4.47 | -10.75 | +0.38 | 223 |
| 20261229/05 | 10 | 0 | 0.22 | 0.00 | 0.22 | 0.09 | +nan | 223 |
| 20261229/06 | 10 | 13 | 3.98 | -2.41 | 1.57 | -1.37 | -1.36 | 144 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 51.19 | -87.92 | -36.73 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.61 | -29.52 | -17.92 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.74 | -11.40 | -7.66 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 42.27 | -47.58 | -5.31 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 2.77 | -6.45 | -3.68 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 3.69 | -7.32 | -3.63 |
| US x Cuba effective ceasefire continues through January 31, 2027? | 3.47 | -6.00 | -2.53 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 9.19 | -11.52 | -2.34 |
| US x Cuba effective ceasefire continues through December 30, 2026? | 13.74 | -4.18 | 9.56 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 14.47 | -4.55 | 9.92 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 22.27 | -11.43 | 10.85 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.54 | -3.12 | 15.42 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 9.97 | 8.47 | 18.44 |
| Will Trump veto the chip export bill? | 22.45 | -1.05 | 21.40 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.62 | 18.01 | 37.63 |
| US strike on Cuba by December 31? | 24.95 | 17.38 | 42.32 |