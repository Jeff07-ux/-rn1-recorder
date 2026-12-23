# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261221/00.

## Since start
- **Hours replayed:** 65 (56.1 h of data).
- **Reward:** $134.21 (pessimistic $57.10, optimistic $199.19).
- **Fill PnL** (marked to mid): $-178.52 on 321 fills, $7,268 traded.
- **Net:** $-44.30, pessimistic $-121.41. That is about $-19 per day (pessimistic $-52).
- **Hours with a positive net:** 29 of 65.

- **Open inventory now:** $231.57 across 8 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $-50.54, pessimistic $-127.65. Inventory at liquidation $225.33 against $231.57 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = -8.86% (pessimistic -24.28%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 8 markets with about $900 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (20.0 h of data).
- **Reward:** $55.31 (pessimistic $24.62, optimistic $84.30).
- **Fill PnL** (marked to mid): $-34.62 on 119 fills, $2,063 traded.
- **Net:** $20.69, pessimistic $-10.00. That is about $25 per day (pessimistic $-12).
- **Hours with a positive net:** 13 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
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
| 20261222/22 | 10 | 13 | 3.55 | -4.31 | -0.75 | -2.51 | +0.67 | 142 |
| 20261222/23 | 11 | 5 | 5.34 | 1.57 | 6.91 | 4.71 | -2.00 | 130 |
| 20261223/00 | 10 | 1 | 2.16 | 2.20 | 4.36 | 3.19 | +1.65 | 117 |
| 20261223/01 | 9 | 2 | 3.00 | -5.50 | -2.50 | -4.08 | -4.00 | 166 |
| 20261223/02 | 9 | 2 | 2.77 | -4.20 | -1.43 | -3.03 | -3.15 | 164 |
| 20261223/03 | 9 | 0 | 1.36 | 1.95 | 3.31 | 2.50 | +nan | 165 |
| 20261223/04 | 9 | 4 | 2.13 | -1.53 | 0.60 | -0.67 | -3.72 | 196 |
| 20261223/05 | 8 | 0 | 2.24 | -16.19 | -13.95 | -15.39 | +nan | 179 |
| 20261223/06 | 9 | 15 | 2.55 | 2.50 | 5.04 | 3.42 | -2.19 | 205 |
| 20261223/07 | 7 | 0 | 1.88 | 2.17 | 4.06 | 2.85 | +nan | 207 |
| 20261223/08 | 7 | 4 | 2.62 | 2.49 | 5.11 | 3.65 | +0.59 | 258 |
| 20261223/09 | 7 | 2 | 0.55 | 1.35 | 1.90 | 1.58 | +0.50 | 242 |
| 20261223/09 | 8 | 2 | 1.52 | -0.01 | 1.51 | 0.58 | -0.44 | 232 |
| 20261223/10 | 8 | 5 | 1.79 | -2.95 | -1.15 | -2.16 | -2.91 | 232 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will Dejan Šoškić be the next Prime Minister of Serbia? | 16.13 | -51.92 | -35.78 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 3.31 | -16.92 | -13.61 |
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 21.37 | -31.39 | -10.02 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 3.08 | -13.00 | -9.92 |
| Will Canada's annual inflation increase by ≤2.2% in December? | 2.54 | -11.24 | -8.69 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 0.37 | -6.00 | -5.63 |
| Will Japan’s November 2026 unemployment rate be 2.4%? | 4.04 | -8.06 | -4.02 |
| Will Trump veto the chip export bill? | 8.30 | -12.05 | -3.76 |
| Will the average Ornn H200 rental price in December 2026 be above $5.50? | 3.42 | 0.00 | 3.42 |
| Liu Guoliang purged by March 31, 2027? | 3.05 | 0.80 | 3.84 |
| Will Spider-Man: Brand New Day have the best domestic opening week in 2026? | 4.85 | -0.60 | 4.25 |
| Will Jake Paul win by decision? | 4.47 | 0.27 | 4.74 |
| O/U 7.5 Rounds | 5.66 | -0.25 | 5.41 |
| Will Canada's GDP growth rate MoM in October 2026 be between 0.2% and 0.3%? | 12.59 | -5.00 | 7.59 |
| Will Spider-Man die in Avengers: Doomsday? | 5.04 | 7.81 | 12.85 |
| Will 4 Jensen Huang affairs be reported by December 31? | 9.36 | 6.15 | 15.50 |