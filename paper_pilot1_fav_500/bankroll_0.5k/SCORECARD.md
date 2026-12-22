# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 51 (44.2 h of data).
- **Reward:** $100.77 (pessimistic $42.02, optimistic $147.99).
- **Fill PnL** (marked to mid): $-158.07 on 266 fills, $6,349 traded.
- **Net:** $-57.30, pessimistic $-116.05. That is about $-31 per day (pessimistic $-63).
- **Hours with a positive net:** 20 of 51.

- **Open inventory now:** $349.25 across 10 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-71.13, pessimistic $-129.88. Inventory at liquidation $335.42 against $349.25 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -11.46% (pessimistic -23.21%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 10 markets with about $1,200 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.3 h of data).
- **Reward:** $50.28 (pessimistic $20.97, optimistic $74.80).
- **Fill PnL** (marked to mid): $-70.97 on 126 fills, $3,241 traded.
- **Net:** $-20.69, pessimistic $-50.00. That is about $-25 per day (pessimistic $-59).
- **Hours with a positive net:** 10 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261221/03 | 3 | 3 | 0.53 | -3.38 | -2.84 | -3.17 | +0.75 | 322 |
| 20261221/04 | 3 | 7 | 0.28 | -4.71 | -4.44 | -4.60 | -0.88 | 197 |
| 20261221/04 | 4 | 3 | 0.74 | -1.61 | -0.87 | -1.31 | -0.49 | 252 |
| 20261221/05 | 3 | 8 | 2.26 | -4.66 | -2.40 | -3.62 | -1.48 | 217 |
| 20261221/06 | 3 | 2 | 1.29 | -9.33 | -8.04 | -8.81 | -11.00 | 253 |
| 20261221/07 | 4 | 8 | 2.28 | -7.10 | -4.82 | -6.04 | -3.41 | 256 |
| 20261221/08 | 4 | 10 | 2.23 | -6.15 | -3.92 | -5.07 | -4.10 | 339 |
| 20261221/09 | 2 | 3 | 1.04 | -4.30 | -3.26 | -3.86 | -0.50 | 279 |
| 20261221/10 | 3 | 0 | 0.06 | -0.36 | -0.30 | -0.33 | +nan | 279 |
| 20261221/10 | 4 | 0 | 0.41 | -4.29 | -3.88 | -4.14 | +nan | 275 |
| 20261221/11 | 2 | 2 | 0.36 | 0.84 | 1.19 | 0.98 | -0.00 | 122 |
| 20261221/12 | 3 | 3 | 0.66 | 1.44 | 2.10 | 1.66 | -0.50 | 104 |
| 20261221/13 | 3 | 9 | 2.44 | -17.11 | -14.67 | -16.14 | -2.52 | 216 |
| 20261221/14 | 4 | 8 | 3.08 | 2.01 | 5.09 | 3.20 | -3.17 | 251 |
| 20261221/15 | 4 | 2 | 1.93 | -5.39 | -3.46 | -4.58 | +1.00 | 241 |
| 20261221/15 | 5 | 0 | 1.14 | -2.34 | -1.20 | -1.95 | +nan | 239 |
| 20261221/16 | 5 | 8 | 2.67 | -10.82 | -8.15 | -9.71 | -2.34 | 201 |
| 20261221/17 | 5 | 2 | 3.71 | -14.89 | -11.18 | -13.36 | -20.83 | 230 |
| 20261221/18 | 4 | 2 | 2.13 | 2.36 | 4.49 | 3.16 | +1.65 | 200 |
| 20261221/19 | 5 | 9 | 1.61 | 5.01 | 6.62 | 5.74 | -0.30 | 258 |
| 20261221/20 | 4 | 2 | 2.92 | 2.68 | 5.60 | 3.85 | +1.52 | 209 |
| 20261221/23 | 3 | 1 | 4.12 | 13.45 | 17.57 | 15.02 | +0.50 | 149 |
| 20261222/00 | 3 | 5 | 2.28 | -7.37 | -5.10 | -6.51 | -0.41 | 106 |
| 20261222/01 | 3 | 5 | 2.95 | -2.25 | 0.71 | -1.00 | -0.00 | 171 |
| 20261222/02 | 5 | 6 | 2.25 | -7.27 | -5.02 | -6.38 | +0.58 | 223 |
| 20261222/03 | 4 | 6 | 2.39 | -9.61 | -7.22 | -8.52 | -0.87 | 183 |
| 20261222/04 | 5 | 3 | 1.32 | 6.83 | 8.15 | 7.31 | -3.04 | 233 |
| 20261222/04 | 5 | 3 | 1.22 | 6.93 | 8.16 | 7.43 | -0.25 | 179 |
| 20261222/05 | 5 | 9 | 3.28 | 2.52 | 5.80 | 3.87 | +0.83 | 109 |
| 20261222/06 | 5 | 7 | 4.30 | -1.81 | 2.49 | -0.08 | +0.38 | 238 |
| 20261222/07 | 4 | 3 | 1.14 | -5.61 | -4.47 | -5.19 | -1.73 | 223 |
| 20261222/08 | 5 | 3 | 2.38 | -5.38 | -3.00 | -4.43 | -0.41 | 263 |
| 20261222/09 | 4 | 3 | 1.00 | 15.40 | 16.39 | 15.76 | -1.84 | 192 |
| 20261222/10 | 5 | 3 | 0.48 | -5.15 | -4.67 | -4.96 | -0.12 | 316 |
| 20261222/10 | 4 | 0 | 1.28 | -3.19 | -1.91 | -2.78 | +nan | 301 |
| 20261222/11 | 4 | 2 | 1.97 | 4.61 | 6.57 | 5.41 | -3.04 | 122 |
| 20261222/12 | 4 | 4 | 3.33 | -33.28 | -29.95 | -32.07 | -1.42 | 369 |
| 20261222/13 | 4 | 10 | 2.06 | -21.77 | -19.71 | -20.73 | +1.86 | 144 |
| 20261222/14 | 6 | 8 | 3.15 | -3.60 | -0.45 | -1.99 | +0.44 | 228 |
| 20261222/15 | 7 | 0 | 1.01 | 8.97 | 9.98 | 9.36 | +nan | 237 |
| 20261222/15 | 6 | 4 | 1.15 | -12.18 | -11.03 | -11.69 | -5.72 | 362 |
| 20261222/16 | 6 | 9 | 2.18 | 10.45 | 12.63 | 11.49 | -1.58 | 218 |
| 20261222/17 | 7 | 14 | 3.16 | 2.36 | 5.52 | 3.69 | +0.07 | 162 |
| 20261222/18 | 8 | 1 | 3.81 | -3.77 | 0.05 | -2.21 | +1.00 | 131 |
| 20261222/19 | 8 | 3 | 3.30 | -4.58 | -1.28 | -3.25 | -1.88 | 156 |
| 20261222/20 | 9 | 2 | 1.55 | -1.86 | -0.31 | -1.27 | -0.03 | 196 |
| 20261222/20 | 9 | 2 | 0.03 | -2.40 | -2.38 | -2.39 | -3.00 | 199 |
| 20261222/21 | 10 | 21 | 2.53 | -7.57 | -5.04 | -6.36 | +0.21 | 349 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.31 | -16.92 | -13.61 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.08 | -13.00 | -9.92 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.37 | -28.16 | -6.79 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.37 | -6.00 | -5.63 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 4.04 | -8.06 | -4.02 |
| Cloudflare warning revealed as an elliptic-curve weakness by March 31? | 1.13 | -3.00 | -1.87 |
| Liu Guoliang purged by December 31, 2027? | 1.83 | 0.30 | 2.13 |
| Will South Korea’s 2026 Annual Inflation be between 2.7% and 2.9%? | 1.56 | 0.63 | 2.19 |
| Will Jake Paul win by decision? | 2.30 | 0.10 | 2.40 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 5.45 | -1.95 | 3.50 |
| Liu Guoliang purged by March 31, 2027? | 3.05 | 0.80 | 3.84 |
| Will Avengers: Doomsday have the best domestic opening week in 2026? | 2.08 | 1.94 | 4.02 |
| Will Spider-Man die in Avengers: Doomsday? | 5.04 | 7.81 | 12.85 |
| Will 4 Jensen Huang affairs be reported by December 31? | 7.70 | 6.81 | 14.51 |