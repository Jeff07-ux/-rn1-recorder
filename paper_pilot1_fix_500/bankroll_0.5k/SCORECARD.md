# Paper trading: rewards bot, bankroll $500 (forward test)

Strategy: `paper_rw_1back_jump_evcap300_cl400_safe`. Size 100 shares a side (or the market's minimum, if larger), exit quote 1 tick closer while inventory is above $250, 1 tick behind the best, quotes pulled 60 s after a 2c mid jump, inventory cap 300 shares.
No real orders. Fills come from the calibrated queue model; rewards from the official formula. Started 20261220/12.

## Since start
- **Hours replayed:** 49 (42.3 h of data).
- **Reward:** $82.58 (pessimistic $37.10, optimistic $121.34).
- **Fill PnL** (marked to mid): $-61.97 on 241 fills, $4,830 traded.
- **Net:** $20.60, pessimistic $-24.87. That is about $12 per day (pessimistic $-14).
- **Hours with a positive net:** 26 of 49.

- **Open inventory now:** $240.96 across 6 tokens. Its marks are included in the fill PnL.
- **Net if everything were sold now** (liquidation value: pairs merged at $1, the rest sold into the recorded book, unsold shares at $0): $15.60, pessimistic $-29.87. Inventory at liquidation $235.96 against $240.96 at mid.
- **Bankroll:** $500, fixed (profits not reinvested). Net since start = +4.12% (pessimistic -4.97%). Markets are chosen each hour by the previous hour's reward per $; last hour quoted 6 markets with about $800 of bids.

## Last 24 hours replayed
- **Hours replayed:** 24 (21.0 h of data).
- **Reward:** $31.67 (pessimistic $12.37, optimistic $49.46).
- **Fill PnL** (marked to mid): $-67.01 on 119 fills, $2,330 traded.
- **Net:** $-35.34, pessimistic $-54.65. That is about $-40 per day (pessimistic $-63).
- **Hours with a positive net:** 12 of 24.

## By hour

| Hour (UTC) | Markets | Fills | Reward $ | Fill PnL $ | Net $ | Net, pessimistic $ | Mark-out 60 s (c) | Inventory $ |
|---|---|---|---|---|---|---|---|---|
| 20261220/13 | 4 | 8 | 1.86 | 3.25 | 5.11 | 3.98 | -1.82 | 85 |
| 20261220/17 | 4 | 0 | 0.35 | 0.00 | 0.35 | 0.16 | +nan | 85 |
| 20261220/18 | 4 | 4 | 3.43 | -3.91 | -0.49 | -1.89 | -1.78 | 2 |
| 20261220/19 | 4 | 1 | 2.39 | -2.19 | 0.20 | -1.21 | -2.00 | 34 |
| 20261220/20 | 4 | 5 | 4.47 | 5.40 | 9.87 | 7.45 | +0.50 | 57 |
| 20261220/21 | 4 | 1 | 4.35 | 0.10 | 4.45 | 2.20 | +0.50 | 104 |
| 20261220/22 | 3 | 5 | 3.19 | -12.63 | -9.44 | -10.95 | +1.08 | 106 |
| 20261220/23 | 4 | 1 | 1.19 | -3.86 | -2.67 | -3.28 | -1.50 | 104 |
| 20261220/23 | 5 | 5 | 5.91 | -12.36 | -6.45 | -8.43 | -6.21 | 193 |
| 20261221/00 | 4 | 12 | 3.40 | 60.12 | 63.52 | 61.58 | -0.34 | 117 |
| 20261221/01 | 4 | 22 | 2.59 | 3.63 | 6.22 | 4.85 | +0.39 | 204 |
| 20261221/02 | 3 | 6 | 0.89 | 14.49 | 15.37 | 14.82 | -0.33 | 242 |
| 20261221/03 | 4 | 2 | 0.73 | -7.39 | -6.65 | -7.09 | +0.50 | 286 |
| 20261221/04 | 5 | 6 | 0.57 | -2.30 | -1.73 | -2.07 | -0.91 | 190 |
| 20261221/04 | 6 | 4 | 0.77 | -1.90 | -1.13 | -1.57 | +0.59 | 294 |
| 20261221/05 | 5 | 14 | 1.94 | 0.45 | 2.38 | 1.31 | -1.83 | 188 |
| 20261221/06 | 5 | 3 | 1.75 | -25.88 | -24.13 | -25.17 | -8.24 | 261 |
| 20261221/07 | 5 | 8 | 2.39 | -2.18 | 0.21 | -1.05 | -3.41 | 271 |
| 20261221/08 | 5 | 6 | 1.68 | -7.60 | -5.92 | -6.81 | -4.55 | 296 |
| 20261221/09 | 4 | 3 | 1.47 | -1.75 | -0.28 | -1.06 | +0.50 | 264 |
| 20261221/10 | 4 | 0 | 0.13 | 0.90 | 1.03 | 0.97 | +nan | 265 |
| 20261221/10 | 4 | 0 | 0.71 | 1.98 | 2.69 | 2.30 | +nan | 267 |
| 20261221/11 | 4 | 0 | 0.31 | -4.05 | -3.74 | -3.92 | +nan | 188 |
| 20261221/12 | 5 | 3 | 0.79 | 2.90 | 3.70 | 3.18 | -0.50 | 193 |
| 20261221/13 | 5 | 15 | 1.51 | -13.34 | -11.83 | -12.73 | -2.03 | 193 |
| 20261221/14 | 5 | 6 | 1.37 | -8.44 | -7.07 | -7.98 | -1.33 | 363 |
| 20261221/15 | 5 | 6 | 0.41 | 0.64 | 1.04 | 0.80 | +0.38 | 354 |
| 20261221/15 | 6 | 2 | 0.35 | -1.11 | -0.76 | -0.97 | -0.01 | 306 |
| 20261221/16 | 5 | 6 | 0.89 | 0.11 | 1.00 | 0.54 | +0.80 | 262 |
| 20261221/17 | 6 | 3 | 1.59 | -17.60 | -16.01 | -16.96 | -19.36 | 286 |
| 20261221/18 | 5 | 6 | 1.21 | -0.80 | 0.40 | -0.32 | +0.29 | 201 |
| 20261221/19 | 5 | 2 | 0.93 | -4.50 | -3.57 | -4.11 | -1.83 | 353 |
| 20261221/20 | 5 | 7 | 0.97 | -1.17 | -0.21 | -0.72 | -0.06 | 213 |
| 20261221/23 | 4 | 0 | 1.14 | 4.04 | 5.18 | 4.44 | +nan | 217 |
| 20261222/00 | 5 | 12 | 2.25 | 3.49 | 5.74 | 4.30 | +0.85 | 181 |
| 20261222/01 | 5 | 6 | 2.30 | 0.87 | 3.17 | 1.74 | +1.00 | 205 |
| 20261222/02 | 6 | 9 | 1.15 | -10.64 | -9.49 | -10.17 | +0.19 | 246 |
| 20261222/03 | 6 | 5 | 1.76 | 1.63 | 3.39 | 2.40 | +0.66 | 253 |
| 20261222/04 | 6 | 1 | 1.18 | 0.38 | 1.56 | 0.82 | -4.50 | 333 |
| 20261222/04 | 6 | 1 | 0.73 | -3.92 | -3.20 | -3.65 | +0.00 | 314 |
| 20261222/05 | 7 | 5 | 2.63 | 3.13 | 5.76 | 4.10 | +0.40 | 259 |
| 20261222/06 | 7 | 7 | 1.35 | 3.01 | 4.36 | 3.51 | +0.24 | 271 |
| 20261222/07 | 7 | 1 | 1.22 | -10.88 | -9.66 | -10.40 | -5.50 | 280 |
| 20261222/08 | 8 | 8 | 2.30 | -2.79 | -0.49 | -1.89 | -0.30 | 276 |
| 20261222/09 | 6 | 4 | 1.19 | 2.19 | 3.38 | 2.63 | +0.50 | 286 |
| 20261222/10 | 7 | 2 | 0.21 | -1.96 | -1.75 | -1.88 | -0.61 | 300 |
| 20261222/10 | 7 | 3 | 1.61 | -1.09 | 0.52 | -0.44 | -0.10 | 232 |
| 20261222/11 | 6 | 2 | 1.43 | -8.24 | -6.81 | -7.72 | -3.10 | 241 |

## Worst and best markets since start

| Market | Reward $ | Fill PnL $ | Net $ |
|---|---|---|---|
| Will the average Ornn B300 rental price in December 2026 be above $10.50? | 5.55 | -26.27 | -20.72 |
| Will between 186 and 187 Deputies vote “Yes” in Feijóo’s first investiture vote? | 2.03 | -15.60 | -13.57 |
| Italy Election: PD & M5S Run in Same Coalition? | 0.75 | -14.20 | -13.45 |
| Will Mexico’s November unemployment rate be less than or equal to 2.8%? | 4.07 | -15.24 | -11.16 |
| Anthropic announces its own chip before 2028? | 5.65 | -14.06 | -8.42 |
| Will Brazil's Q4 2026 GDP growth rate (QoQ) be between -0.2% and 0.0%? | 2.56 | -4.78 | -2.22 |
| Will the US Section 232 tariff rate on Canadian primary aluminum be >40-50% on D | 1.61 | -3.57 | -1.96 |
| Will the Bank of Israel make no change to the Bank of Israel Interest Rate at th | 0.18 | -1.89 | -1.71 |
| Will Marine Le Pen win the most votes in the first round of the 2027 French pres | 1.56 | 0.00 | 1.56 |
| Will Aaron Rodgers not sign with a team by January 11, 2027? | 2.55 | 0.00 | 2.55 |
| Will Mexico GDP growth in Q4 2026 be between 2.5% and 3.0%? | 2.01 | 0.76 | 2.77 |
| Will the median home value in NYC be between $445,000 and $458,000 on December 3 | 0.73 | 2.30 | 3.03 |
| Will the next governing coalition of New Zealand include National + ACT + NZF? | 3.57 | 0.00 | 3.57 |
| Will 4 Jensen Huang affairs be reported by December 31? | 2.48 | 2.21 | 4.68 |
| Liu Guoliang purged by March 31, 2027? | 3.15 | 3.40 | 6.55 |
| Will Spider-Man die in Avengers: Doomsday? | 18.07 | 62.15 | 80.21 |