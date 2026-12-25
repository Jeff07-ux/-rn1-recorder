# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261223/16.

## Since start
- **Hours replayed:** 48 (41.4 h of data).
- **Reward:** $153.34 (pessimistic $69.66, optimistic $200.55).
- **Fill PnL** (marked to mid): $-107.19 on 152 fills, $3,012 traded.
- **Net:** $46.14, pessimistic $-37.53. That is about $27 per day (pessimistic $-22).
- **Hours with a positive net:** 27 of 48.

- **Open inventory now:** $167.31 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $40.71, pessimistic $-42.96. Inventory at liquidation $161.88 against $167.31 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +9.23% (pessimistic -7.51%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 9 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.9 h of data).
- **Reward:** $52.30 (pessimistic $20.96, optimistic $72.14).
- **Fill PnL** (marked to mid): $-65.46 on 90 fills, $1,619 traded.
- **Net:** $-13.16, pessimistic $-44.50. That is about $-15 per day (pessimistic $-51).
- **Hours with a positive net:** 11 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261223/16 | 4 | 3 | 4.87 | -6.53 | -1.66 | -3.13 | -5.73 | 185 |
| 20261223/17 | 4 | 2 | 5.22 | 1.18 | 6.40 | 4.64 | +4.50 | 190 |
| 20261223/18 | 4 | 1 | 5.04 | -12.95 | -7.91 | -10.60 | +5.50 | 174 |
| 20261223/19 | 4 | 4 | 4.85 | -3.54 | 1.32 | -1.51 | -3.50 | 184 |
| 20261223/19 | 4 | 0 | 0.16 | -1.00 | -0.84 | -0.93 | +nan | 183 |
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
| 20261224/11 | 6 | 2 | 4.39 | 5.41 | 9.80 | 7.32 | -2.90 | 155 |
| 20261224/12 | 4 | 5 | 4.25 | -5.00 | -0.76 | -3.39 | -0.60 | 179 |
| 20261224/13 | 4 | 1 | 2.65 | 3.17 | 5.82 | 4.13 | -0.50 | 152 |
| 20261224/14 | 5 | 2 | 2.45 | -1.58 | 0.87 | -0.63 | +0.24 | 155 |
| 20261224/15 | 5 | 4 | 1.74 | -30.18 | -28.44 | -29.41 | -14.25 | 195 |
| 20261224/16 | 7 | 2 | 0.99 | 4.25 | 5.24 | 4.66 | +1.00 | 233 |
| 20261224/16 | 7 | 4 | 3.16 | 6.58 | 9.74 | 7.37 | +0.73 | 254 |
| 20261224/17 | 6 | 12 | 2.00 | -39.09 | -37.09 | -38.26 | -8.21 | 191 |
| 20261224/18 | 7 | 1 | 3.00 | -6.20 | -3.21 | -4.94 | +0.00 | 184 |
| 20261224/19 | 5 | 2 | 2.78 | -8.07 | -5.30 | -6.86 | -5.15 | 232 |
| 20261224/20 | 6 | 5 | 2.38 | 3.06 | 5.44 | 4.13 | +0.60 | 179 |
| 20261224/21 | 7 | 7 | 2.61 | 1.40 | 4.02 | 2.44 | -2.62 | 357 |
| 20261224/21 | 6 | 1 | 0.42 | -14.69 | -14.26 | -14.48 | +1.00 | 338 |
| 20261224/22 | 7 | 5 | 0.68 | -3.50 | -2.82 | -3.24 | +0.51 | 244 |
| 20261224/23 | 8 | 2 | 0.98 | -14.68 | -13.70 | -14.37 | -6.26 | 207 |
| 20261225/00 | 6 | 8 | 1.86 | 68.11 | 69.97 | 68.85 | -1.17 | 221 |
| 20261225/01 | 5 | 0 | 0.18 | 1.97 | 2.15 | 2.02 | +nan | 223 |
| 20261225/02 | 8 | 2 | 2.09 | -1.15 | 0.94 | -0.05 | +1.33 | 234 |
| 20261225/03 | 7 | 0 | 0.75 | -0.45 | 0.30 | -0.09 | +nan | 233 |
| 20261225/03 | 7 | 0 | 0.93 | -0.73 | 0.20 | -0.40 | +nan | 204 |
| 20261225/04 | 8 | 9 | 3.27 | -7.62 | -4.35 | -6.43 | -2.62 | 143 |
| 20261225/05 | 8 | 5 | 2.97 | 3.34 | 6.31 | 4.63 | -1.50 | 101 |
| 20261225/06 | 8 | 5 | 3.47 | -8.29 | -4.82 | -6.93 | -3.65 | 115 |
| 20261225/07 | 7 | 3 | 4.17 | -5.59 | -1.42 | -3.74 | -2.24 | 163 |
| 20261225/08 | 6 | 2 | 1.52 | -1.98 | -0.46 | -1.44 | +1.50 | 177 |
| 20261225/08 | 6 | 0 | 0.88 | 1.51 | 2.39 | 1.81 | +nan | 179 |
| 20261225/09 | 8 | 7 | 2.32 | -21.59 | -19.27 | -20.64 | -2.64 | 190 |
| 20261225/10 | 10 | 2 | 2.85 | -7.85 | -4.99 | -6.72 | -2.75 | 205 |
| 20261225/11 | 10 | 1 | 3.93 | -15.16 | -11.23 | -13.65 | -2.00 | 181 |
| 20261225/12 | 9 | 7 | 3.10 | 5.20 | 8.30 | 6.49 | -3.70 | 167 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 14.28 | -41.76 | -27.48 |
| Will the Houthis successfully target shipping by December 31, 2026? | 4.20 | -20.34 | -16.14 |
| Will Trump veto the chip export bill? | 22.29 | -35.68 | -13.39 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 14.05 | -22.18 | -8.13 |
| Will the Ornn B200 Index be at least $7.00 on December 31, 2026? | 1.77 | -6.45 | -4.68 |
| Will no Fed rate cuts happen in 2027? | 2.01 | -4.75 | -2.74 |
| Trump tries to fire Warsh by December 31, 2027? | 1.71 | -4.00 | -2.29 |
| Will the average Ornn H100 rental price in December 2026 be above $2.80? | 25.47 | -25.86 | -0.39 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 1.86 | 0.00 | 1.86 |
| Will the US national average gas price be between $3.3400 and $3.3499 on Decembe | 2.48 | 0.00 | 2.48 |
| McEntee's Republican nomination odds hit 12% by March 31? | 2.91 | 0.60 | 3.51 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 4.17 | 0.00 | 4.17 |
| Will the US national average gas price be between $3.3700 and $3.3799 on Decembe | 4.67 | 0.00 | 4.67 |
| Will the US national average gas price be between $3.3500 and $3.3599 on Decembe | 5.01 | 0.00 | 5.01 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 18.44 | -3.12 | 15.32 |
| O/U 7.5 Rounds | 2.74 | 72.23 | 74.97 |