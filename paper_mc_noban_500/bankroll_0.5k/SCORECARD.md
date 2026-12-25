# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 53 (45.9 h of data).
- **Reward:** $189.04 (pessimistic $84.49, optimistic $252.71).
- **Fill PnL** (marked to mid): $-142.85 on 216 fills, $4,104 traded.
- **Net:** $46.19, pessimistic $-58.36. That is about $24 per day (pessimistic $-30).
- **Hours with a positive net:** 34 of 53.

- **Open inventory now:** $194.34 across 7 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $39.57, pessimistic $-64.98. Inventory at liquidation $187.72 against $194.34 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +9.24% (pessimistic -11.67%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $1,000 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.8 h of data).
- **Reward:** $77.32 (pessimistic $31.33, optimistic $111.49).
- **Fill PnL** (marked to mid): $-57.62 on 124 fills, $2,286 traded.
- **Net:** $19.70, pessimistic $-26.28. That is about $23 per day (pessimistic $-30).
- **Hours with a positive net:** 17 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/20 | 4 | 2 | 3.90 | 5.09 | 8.98 | 6.61 | +3.44 | 217 |
| 20261223/21 | 5 | 2 | 8.47 | -8.88 | -0.41 | -5.39 | +1.89 | 232 |
| 20261223/22 | 5 | 7 | 5.83 | -3.45 | 2.37 | -0.91 | -1.04 | 245 |
| 20261223/23 | 4 | 4 | 3.59 | 22.42 | 26.01 | 24.42 | -1.94 | 140 |
| 20261224/00 | 3 | 1 | 6.27 | -2.15 | 4.11 | 1.55 | -4.00 | 145 |
| 20261224/01 | 4 | 0 | 3.45 | 3.32 | 6.77 | 4.96 | +nan | 148 |
| 20261224/01 | 5 | 0 | 3.88 | -1.83 | 2.05 | -0.16 | +nan | 147 |
| 20261224/02 | 5 | 5 | 6.08 | -6.08 | 0.00 | -2.87 | -2.86 | 168 |
| 20261224/03 | 5 | 0 | 4.87 | 0.79 | 5.66 | 3.00 | +nan | 169 |
| 20261224/04 | 5 | 0 | 5.24 | 3.08 | 8.31 | 5.75 | +nan | 172 |
| 20261224/05 | 6 | 9 | 6.49 | 13.60 | 20.10 | 16.79 | -2.41 | 163 |
| 20261224/06 | 6 | 6 | 6.17 | -6.80 | -0.63 | -3.98 | -0.87 | 197 |
| 20261224/10 | 4 | 0 | 0.20 | -14.06 | -13.87 | -13.95 | +nan | 183 |
| 20261224/11 | 6 | 8 | 5.02 | 3.25 | 8.27 | 5.47 | -2.56 | 239 |
| 20261224/12 | 4 | 10 | 1.21 | -2.10 | -0.89 | -1.71 | -0.92 | 212 |
| 20261224/13 | 5 | 8 | 2.95 | -28.13 | -25.18 | -26.87 | -4.22 | 244 |
| 20261224/14 | 5 | 2 | 2.35 | 22.29 | 24.64 | 23.22 | -3.39 | 263 |
| 20261224/15 | 5 | 1 | 3.35 | -66.76 | -63.40 | -65.60 | -1.00 | 266 |
| 20261224/16 | 6 | 1 | 1.69 | 11.70 | 13.39 | 12.30 | +1.50 | 207 |
| 20261224/16 | 6 | 0 | 1.31 | -1.95 | -0.64 | -1.48 | +nan | 205 |
| 20261224/17 | 5 | 4 | 1.59 | 11.10 | 12.69 | 11.81 | -3.65 | 236 |
| 20261224/18 | 5 | 3 | 2.25 | -7.16 | -4.91 | -6.30 | -0.25 | 230 |
| 20261224/19 | 5 | 4 | 2.35 | -16.44 | -14.09 | -15.43 | -1.68 | 222 |
| 20261224/20 | 5 | 5 | 3.08 | 6.75 | 9.83 | 8.23 | +0.60 | 171 |
| 20261224/21 | 6 | 4 | 3.26 | 0.94 | 4.20 | 2.38 | -0.17 | 212 |
| 20261224/21 | 6 | 0 | 0.29 | 0.18 | 0.46 | 0.30 | +nan | 212 |
| 20261224/22 | 7 | 12 | 2.67 | -35.72 | -33.05 | -34.51 | -5.79 | 249 |
| 20261224/23 | 7 | 13 | 2.37 | 6.23 | 8.61 | 7.14 | -1.47 | 187 |
| 20261225/00 | 6 | 6 | 3.66 | -7.25 | -3.59 | -5.73 | -2.84 | 277 |
| 20261225/01 | 6 | 3 | 1.82 | -6.13 | -4.31 | -5.41 | -3.40 | 220 |
| 20261225/02 | 8 | 9 | 2.29 | -9.67 | -7.38 | -8.73 | -3.79 | 279 |
| 20261225/03 | 7 | 0 | 0.84 | 0.40 | 1.24 | 0.72 | +nan | 279 |
| 20261225/03 | 8 | 0 | 1.50 | -1.27 | 0.23 | -0.67 | +nan | 273 |
| 20261225/04 | 8 | 1 | 2.76 | 3.80 | 6.56 | 4.88 | +0.00 | 129 |
| 20261225/05 | 8 | 9 | 4.95 | 2.18 | 7.13 | 4.21 | -3.46 | 234 |
| 20261225/06 | 7 | 9 | 6.55 | 1.97 | 8.52 | 4.52 | -1.62 | 225 |
| 20261225/07 | 7 | 6 | 5.23 | 3.13 | 8.36 | 5.22 | -1.84 | 99 |
| 20261225/08 | 7 | 1 | 2.38 | -0.93 | 1.45 | 0.07 | -8.15 | 98 |
| 20261225/08 | 6 | 0 | 1.23 | -0.17 | 1.06 | 0.28 | +nan | 98 |
| 20261225/09 | 7 | 10 | 3.94 | -3.40 | 0.54 | -1.91 | -0.97 | 118 |
| 20261225/10 | 9 | 6 | 2.71 | 11.66 | 14.37 | 12.74 | -3.24 | 122 |
| 20261225/11 | 9 | 9 | 5.77 | -3.66 | 2.11 | -1.52 | -0.01 | 129 |
| 20261225/12 | 7 | 9 | 7.29 | 1.72 | 9.01 | 5.09 | -1.90 | 253 |
| 20261225/13 | 6 | 0 | 3.86 | 1.30 | 5.16 | 2.91 | +nan | 255 |
| 20261225/17 | 6 | 0 | 2.20 | -9.06 | -6.86 | -8.23 | +nan | 246 |
| 20261225/18 | 8 | 1 | 2.88 | 5.15 | 8.03 | 6.31 | -3.00 | 288 |
| 20261225/19 | 8 | 6 | 3.68 | -10.42 | -6.75 | -8.95 | -1.63 | 251 |
| 20261225/20 | 8 | 10 | 3.18 | -8.58 | -5.40 | -7.38 | -0.43 | 194 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the Houthis successfully target shipping by December 31, 2026? | 18.50 | -75.88 | -57.38 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.39 | -6.45 | -5.06 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 0.68 | -2.98 | -2.30 |
| Trump tries to fire Warsh by December 31, 2027? | 1.71 | -4.00 | -2.29 |
| Will South Korea's SA Unemployment Rate increase between November and December 2 | 2.49 | -4.38 | -1.89 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 4.32 | -5.58 | -1.25 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.01 | 0.00 | 0.01 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 0.04 | 0.00 | 0.04 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.01 | 0.00 | 5.01 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 23.02 | -17.86 | 5.15 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 5.67 | 0.00 | 5.67 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 9.88 | 2.10 | 11.98 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.54 | -3.12 | 15.42 |
| Will Trump veto the chip export bill? | 22.45 | -1.05 | 21.40 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 48.39 | -18.79 | 29.60 |