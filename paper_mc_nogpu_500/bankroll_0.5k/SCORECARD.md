# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 52 (44.9 h of data).
- **Reward:** $148.93 (pessimistic $69.81, optimistic $191.09).
- **Fill PnL** (marked to mid): $-42.82 on 158 fills, $2,857 traded.
- **Net:** $106.12, pessimistic $26.99. That is about $57 per day (pessimistic $14).
- **Hours with a positive net:** 33 of 52.

- **Open inventory now:** $114.68 across 5 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $104.49, pessimistic $25.36. Inventory at liquidation $113.05 against $114.68 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +21.22% (pessimistic +5.40%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $43.49 (pessimistic $17.89, optimistic $64.83).
- **Fill PnL** (marked to mid): $44.55 on 64 fills, $1,041 traded.
- **Net:** $88.04, pessimistic $62.44. That is about $101 per day (pessimistic $72).
- **Hours with a positive net:** 19 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/19 | 3 | 0 | 0.06 | 0.00 | 0.06 | 0.02 | +nan | 102 |
| 20261223/20 | 5 | 2 | 3.45 | 2.09 | 5.54 | 3.43 | +3.44 | 133 |
| 20261223/21 | 5 | 2 | 6.78 | -13.20 | -6.43 | -10.38 | +1.89 | 73 |
| 20261223/22 | 5 | 7 | 7.15 | -3.45 | 3.70 | -0.45 | -1.04 | 86 |
| 20261223/23 | 5 | 1 | 4.86 | 24.45 | 29.31 | 27.07 | -5.00 | 79 |
| 20261224/00 | 5 | 5 | 8.60 | -15.08 | -6.48 | -10.28 | -3.65 | 101 |
| 20261224/01 | 4 | 0 | 2.32 | 6.32 | 8.65 | 7.45 | +nan | 107 |
| 20261224/01 | 5 | 2 | 2.77 | -6.68 | -3.92 | -5.51 | -4.00 | 152 |
| 20261224/02 | 5 | 5 | 4.74 | -23.11 | -18.37 | -20.56 | -4.21 | 201 |
| 20261224/03 | 4 | 0 | 3.51 | 3.17 | 6.68 | 5.06 | +nan | 204 |
| 20261224/04 | 4 | 2 | 4.19 | -8.54 | -4.35 | -6.25 | -0.77 | 205 |
| 20261224/05 | 4 | 5 | 5.82 | 23.03 | 28.85 | 26.20 | -3.82 | 184 |
| 20261224/06 | 5 | 3 | 5.66 | 11.20 | 16.86 | 14.10 | +0.00 | 194 |
| 20261224/10 | 4 | 0 | 0.16 | -3.57 | -3.41 | -3.47 | +nan | 190 |
| 20261224/11 | 5 | 0 | 2.62 | -5.53 | -2.91 | -4.25 | +nan | 94 |
| 20261224/12 | 6 | 1 | 1.94 | -9.21 | -7.27 | -8.51 | +0.00 | 115 |
| 20261224/13 | 4 | 9 | 3.43 | -9.54 | -6.11 | -8.03 | -4.12 | 213 |
| 20261224/14 | 4 | 2 | 2.53 | 17.57 | 20.11 | 18.66 | -0.46 | 217 |
| 20261224/15 | 4 | 1 | 4.52 | -61.41 | -56.89 | -59.60 | -1.00 | 125 |
| 20261224/16 | 5 | 3 | 1.61 | 8.30 | 9.90 | 8.85 | +1.07 | 168 |
| 20261224/16 | 6 | 5 | 1.46 | -1.40 | 0.06 | -0.85 | -2.26 | 364 |
| 20261224/17 | 5 | 14 | 2.10 | 10.56 | 12.66 | 11.38 | -6.61 | 207 |
| 20261224/18 | 6 | 6 | 2.87 | -14.22 | -11.35 | -13.09 | -0.15 | 196 |
| 20261224/19 | 5 | 1 | 1.96 | -9.77 | -7.80 | -8.94 | -2.00 | 200 |
| 20261224/20 | 6 | 10 | 2.31 | -4.18 | -1.87 | -3.14 | -0.25 | 281 |
| 20261224/21 | 6 | 1 | 2.42 | 9.45 | 11.86 | 10.53 | -0.00 | 342 |
| 20261224/21 | 6 | 0 | 0.40 | -18.16 | -17.76 | -17.96 | +nan | 324 |
| 20261224/22 | 7 | 10 | 0.44 | 6.58 | 7.02 | 6.75 | -1.37 | 318 |
| 20261224/23 | 6 | 3 | 1.12 | 3.80 | 4.92 | 4.17 | -0.96 | 246 |
| 20261225/00 | 7 | 5 | 0.70 | 76.95 | 77.66 | 77.23 | +6.02 | 236 |
| 20261225/01 | 5 | 3 | 0.98 | 3.58 | 4.56 | 3.97 | +0.50 | 161 |
| 20261225/02 | 7 | 2 | 1.55 | 1.80 | 3.35 | 2.38 | +1.33 | 175 |
| 20261225/03 | 6 | 0 | 0.62 | -0.19 | 0.43 | 0.06 | +nan | 174 |
| 20261225/03 | 6 | 0 | 1.30 | -0.99 | 0.32 | -0.48 | +nan | 123 |
| 20261225/04 | 7 | 1 | 1.88 | -7.54 | -5.66 | -6.78 | -12.00 | 165 |
| 20261225/05 | 6 | 5 | 1.97 | 2.34 | 4.31 | 3.20 | -1.50 | 121 |
| 20261225/06 | 6 | 7 | 1.93 | -5.68 | -3.76 | -4.87 | -1.85 | 79 |
| 20261225/07 | 8 | 1 | 3.45 | -0.05 | 3.40 | 1.47 | -3.00 | 67 |
| 20261225/08 | 6 | 0 | 0.80 | -0.21 | 0.59 | 0.07 | +nan | 67 |
| 20261225/08 | 6 | 0 | 0.27 | 0.00 | 0.27 | 0.10 | +nan | 67 |
| 20261225/09 | 7 | 0 | 2.58 | -0.64 | 1.94 | 0.48 | +nan | 49 |
| 20261225/10 | 7 | 2 | 3.05 | -1.80 | 1.25 | -0.47 | -2.75 | 70 |
| 20261225/11 | 7 | 4 | 4.10 | 1.10 | 5.20 | 2.72 | +0.47 | 98 |
| 20261225/12 | 8 | 9 | 4.16 | 0.01 | 4.18 | 1.74 | -4.58 | 128 |
| 20261225/13 | 7 | 0 | 2.05 | 0.85 | 2.90 | 1.63 | +nan | 129 |
| 20261225/17 | 8 | 0 | 1.10 | 0.67 | 1.77 | 1.09 | +nan | 130 |
| 20261225/18 | 8 | 0 | 2.25 | -23.79 | -21.55 | -22.93 | +nan | 93 |
| 20261225/19 | 9 | 1 | 2.06 | 0.65 | 2.72 | 1.47 | -1.50 | 115 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 5.19 | -45.11 | -39.92 |
| Will PPI YoY be 5.2% or less in December? | 2.06 | -12.00 | -9.94 |
| O/U 5.5 Rounds | 3.73 | -13.20 | -9.46 |
| Will India’s Unemployment Rate increase in December? | 2.76 | -5.50 | -2.74 |
| Trump tries to fire Warsh by December 31, 2027? | 1.78 | -4.00 | -2.22 |
| Will China’s CPI increase by between 0.5% and 0.6% over the 12 month period endi | 3.24 | -5.08 | -1.84 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.00 | 0.00 | 0.00 |
| McEntee's Republican nomination odds dip to 5% by March 31? | 4.40 | -0.63 | 3.76 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| McEntee's Republican nomination odds hit 12% by March 31? | 4.23 | 1.60 | 5.83 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 6.22 | 0.00 | 6.22 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 16.23 | 0.09 | 16.32 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 20.72 | -3.12 | 17.61 |
| Will Trump veto the chip export bill? | 21.87 | 3.07 | 24.94 |
| O/U 7.5 Rounds | 8.30 | 83.21 | 91.50 |