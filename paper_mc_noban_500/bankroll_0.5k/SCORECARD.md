# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 150 (129.8 h of data).
- **Reward:** $486.61 (pessimistic $204.03, optimistic $677.83).
- **Fill PnL** (marked to mid): $-311.25 on 1,123 fills, $21,095 traded.
- **Net:** $175.36, pessimistic $-107.22. That is about $32 per day (pessimistic $-20).
- **Hours with a positive net:** 88 of 150.

- **Open inventory now:** $183.95 across 9 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $169.82, pessimistic $-112.76. Inventory at liquidation $178.41 against $183.95 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +35.07% (pessimistic -21.44%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 11 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.6 h of data).
- **Reward:** $88.46 (pessimistic $35.11, optimistic $131.78).
- **Fill PnL** (marked to mid): $-37.51 on 89 fills, $2,117 traded.
- **Net:** $50.95, pessimistic $-2.40. That is about $59 per day (pessimistic $-3).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261227/16 | 9 | 19 | 2.55 | -7.82 | -5.27 | -6.59 | +0.20 | 122 |
| 20261227/17 | 10 | 24 | 10.35 | 13.73 | 24.08 | 19.08 | -0.99 | 116 |
| 20261227/18 | 9 | 86 | 7.51 | -20.46 | -12.96 | -16.80 | -0.05 | 170 |
| 20261227/19 | 8 | 19 | 3.41 | -2.27 | 1.14 | -0.83 | -0.74 | 184 |
| 20261227/20 | 10 | 15 | 2.11 | 4.77 | 6.88 | 5.53 | -0.87 | 167 |
| 20261227/20 | 8 | 1 | 0.62 | -0.35 | 0.27 | -0.12 | +3.00 | 163 |
| 20261227/21 | 9 | 18 | 3.60 | 2.18 | 5.77 | 3.37 | -1.46 | 174 |
| 20261227/22 | 11 | 15 | 2.95 | 3.52 | 6.47 | 4.38 | -0.56 | 264 |
| 20261227/23 | 9 | 12 | 2.84 | 3.57 | 6.42 | 4.58 | -0.72 | 146 |
| 20261228/00 | 8 | 25 | 3.04 | 4.52 | 7.55 | 5.45 | +0.34 | 245 |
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

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 51.19 | -87.92 | -36.73 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 11.61 | -29.52 | -17.92 |
| McEntee's Republican nomination odds hit 12% by March 31? | 3.74 | -11.40 | -7.66 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 42.27 | -47.58 | -5.31 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 2.77 | -6.45 | -3.68 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 3.69 | -7.32 | -3.63 |
| Will "The Invite" be nominated for Best Director at the 2027 BAFTA Awards? | 0.92 | -3.50 | -2.58 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 9.19 | -11.52 | -2.34 |
| U.S. aircraft carrier enters SOUTHCOM by March 31, 2027? | 8.39 | 0.54 | 8.94 |
| US x Cuba effective ceasefire continues through January 15, 2027? | 14.20 | -4.66 | 9.54 |
| Will voter turnout in the first round of the 2026 Serbia presidential election b | 22.27 | -11.43 | 10.85 |
| Miguel Díaz-Canel out as leader of Cuba by January 31, 2027? | 8.86 | 5.23 | 14.09 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.54 | -3.12 | 15.42 |
| Will Trump veto the chip export bill? | 22.45 | -1.05 | 21.40 |
| Will Sheikh Hasina return to Bangladesh by December 31? | 19.62 | 18.01 | 37.63 |
| US strike on Cuba by December 31? | 24.95 | 17.38 | 42.32 |